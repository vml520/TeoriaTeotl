# Study II — open questions

*As of 25 November 2026. Each question is stated in the framework's own terms, with what is already in
hand and what would settle it.*

This is the work the native framework still owes. It is not a list of the ways the framework falls short
of other theories: agreement with another theory is a consistency check, not a goal, and measurement is
the only external judge. Nothing here is listed as missing from nature. Light, matter and the quantum rules
plainly exist; what is open is drawing them from the turning.

The list has two parts. **The sky (S1–S3)** holds the questions measurement can answer, ordered by how
soon they can decide. **What the framework owes itself (D1–D11)** holds the derivations, ordered most
fundamental first.

**How the work proceeds.** One question at a time, by one route, with one pre-registration. If the test
fails, the failure is recorded here and a different path is taken. A question is not split into
sub-questions.

**How to read an entry.** *In hand* is what has already been checked, with the script that checks it (in
[`code/`](code/)). *Would settle it* is the criterion; it is written into a pre-registration in
[`preregs/`](preregs/) before anything is run. *Tried* lists routes that have closed, so that they are not
run again. Results marked *working notes* come from the project's internal record and have not yet been
redone in this study; under Study II's rules they are leads, not results.

When a question is answered, its entry stays here, dated, with the answer and the script that gives it.
Entries are not deleted.

Energies that meet measurement are given in electron-volts, because that is how measurements report them.
For scale, the tick's own energy is E₀ = h/τ₀ = 3.06 × 10²⁸ eV; every threshold below is a small fraction
of it.

---

## The sky

### S1. Does any nucleus arrive above its ceiling? *(measurement — the soonest decisive test)*

**Question.** On ticking time a particle with mass outruns light above E_c = √(mc²E₀/π), and in empty
space it sheds energy until it falls back below that energy (vacuum Cherenkov radiation). For a nucleon,
E_c = 3.02 × 10¹⁸ eV. A nucleus of A nucleons shares its energy among them, so it can carry A times as
much. The question at each energy E is whether anything lighter than A = E/(3.02 × 10¹⁸ eV) arrives.

| nucleus | proton | helium (A = 4) | nitrogen (14) | silicon (28) | iron (56) |
|---|---|---|---|---|---|
| highest energy it can carry | 3.0 × 10¹⁸ eV | 1.2 × 10¹⁹ eV | 4.2 × 10¹⁹ eV | 8.5 × 10¹⁹ eV | 1.7 × 10²⁰ eV |

**In hand.** The threshold and the published-bound rows, from `paper_numbers_2026_11_15.py`. Its threshold
formula reproduces Table 2 of Saveliev, Maccione and Sigl (arXiv:1101.2903) row by row, which serves as the
control. Pure protons up to ~10²⁰ eV exclude the effect by 5.7 orders, and helium and oxygen at 10²⁰ eV
exclude it too; iron at 10²⁰ eV allows it. In the literature's parametrisation the size of the effect is
fixed at η = π/6; there is no free amplitude.

**The test starts just above the ceiling, not only at the top of the spectrum.** At 6 × 10¹⁸ eV it already
forbids protons; at 2 × 10¹⁹ eV, helium; at 10²⁰ eV, anything lighter than about 33 nucleons. The essay
states the condition at the top of the spectrum, where the published bounds sit. The comparison has to be
made in every energy bin above 3 × 10¹⁸ eV.

**Would settle it.** The per-nucleus ceiling set against the published composition fits, bin by bin.
Composition is inferred from the depth at which air showers peak, usually as fractions of a few mass
groups, and the inferred fractions depend on the model of particle collisions used. The pre-registration
must fix three things before the comparison is made: the fits to be used, how their energy-scale
uncertainty enters, and the rule for refutation. The proposed rule is that the framework is refuted if, in
any bin above 3 × 10¹⁸ eV, the fitted fraction lighter than the ceiling is inconsistent with zero under
every collision model. A heavy spectrum confirms nothing, because ordinary astrophysics expects one too.

**Known difficulties.** The Pierre Auger Observatory finds the mix growing heavier with energy, which is
the direction the framework needs. The Telescope Array reads its own highest-energy data as light, though
from few events. Two single events have been recorded above 2 × 10²⁰ eV, Fly's Eye (1991) and Telescope
Array (2021), and both exceed the iron ceiling at their stated energies. The 2021 event falls below it,
(1.64 ± 0.19) × 10²⁰ eV against 1.69 × 10²⁰ eV, only if its energy sits at the low end of the quoted range
and the primary is iron.

**Status.** Not compared — by us, or as far as we know by anyone holding the size of the effect fixed
rather than free. It may already go against the framework. The thresholds rest on three numbers that are
not yet derived (D9). They are bridge P2′'s ceilings. Under the other bridge in play (P2), each nucleus has
a different ceiling, set by its spontaneous break-up rather than by vacuum Cherenkov radiation. P2's ceilings
are computed in `s1_p2_thresholds.py` ([prereg](preregs/S1_P2_thresholds_prereg.md)): ⁴He 1.1 × 10¹⁹ eV,
¹⁶O 2.4 × 10¹⁹ eV, ⁵⁶Fe 4.7 × 10¹⁹ eV (see *The two bridges, mapped*). S1 tests both bridges.

**Compared 22 November 2026: P2 refuted at the stated values; P2′ survives.**
([prereg](preregs/S1_comparison_prereg.md), [`code/s1_comparison.py`](code/s1_comparison.py), using the Pierre
Auger Observatory's surface-detector X_max, *Phys. Rev. D* 111, 022003, 2025.)
- **P2.** Above iron's break-up ceiling only protons arrive under P2. The top three bins (5.5–10 × 10¹⁹ eV,
  193 events) are heavy under every model: ⟨ln A⟩ is 1.8–3.2, a violation of 3.3–5.5σ. Their shower widths
  (21–25 g/cm²) are far from a proton's (56 g/cm²). Escaping would need κ ≥ 11 (outside its stated range),
  or a nucleon coefficient suppressed below 1/11, or a break-up slower than assumed.
- **P2′.** It survives, which confirms nothing. Its largest strain is 3.4σ under QGSJetII-04, which the data
  disfavours.
- The Telescope Array's light reading of its top bins has not yet been compared.

### S2. Is there light above 1.41 × 10¹⁷ eV? *(measurement)*

**Question.** By the same dispersion, a particle of light above E_th = (2/√π)√(m_e c² E₀) = 1.41 × 10¹⁷ eV
splits of its own accord into an electron and a positron. So no light should arrive above that energy.

**In hand.** The threshold is solved with the full dispersions at 60 significant digits in
`paper_numbers_2026_11_15.py`; dropping the electron's own lattice term gives 1.31 × 10¹⁷ eV. The most
energetic light yet detected is about 2.5 × 10¹⁵ eV (LHAASO, 2024), more than fifty times below the
threshold. The Pierre Auger Observatory's photon searches reach above 2 × 10¹⁷ eV (arXiv:2205.14864).

**Would settle it.** The test is one-sided. A single confirmed photon above the threshold refutes the
framework. Seeing none confirms nothing, since standard physics expects few photons there.

**Status.** Standing, with two conditions. If electrons sit on a first-order time difference, light never
splits and the prediction disappears (D9). And like S1, it tests bridge P2′; under P2 light does not
split (D1, D2).

### S3. Does a warm object held in two places lose its coherence? *(measurement — remote)*

**Question.** Gravity slows clocks, mass is a rate, and rates that differ stop acting together. These are
one statement, so the framework cannot switch the effect off. A warm object held in two places, one
slightly above the other, must lose its superposition. If an object of more than about 1.1 × 10¹¹ atoms
were held in two places a millimetre apart for a second at room temperature, the framework would be wrong.

**In hand.** The threshold comes from Pikovski, Zych, Costa and Brukner (*Nature Physics* 11, 668, 2015),
Eq. 3, which uses the fluctuation of the internal energy. `paper_numbers_2026_11_15.py` gives
1.1 × 10¹¹ atoms at 300 K, 1 mm and 1 s; 1.1 × 10¹³ at 0.1 s or 0.1 mm; and 9.8 × 10¹¹ at 100 K. The
paper's own worked example is reproduced as 1.04 ms against its ~1 ms, which serves as the control. The
largest objects yet put through a matter-wave interferometer have a little over 7000 atoms (Pedalino et
al., *Nature* 649, 866, 2026), some seven orders of magnitude short.

**Would settle it.** An interferometer that reaches the threshold. Two caveats apply. Bonder, Okon and
Sudarsky (*Nature Physics* 12, 2, 2016) argue that the effect depends on the choice of reference frame
and is not observable, and that dispute is not settled. And the effect follows from ordinary quantum
mechanics and gravity: it exposes the framework but does not fingerprint it.

---

## The two bridges, mapped

D1 reduced the quantum rules to a jitter at each tick plus a bridge from settling rates to rates of turning.
Two bridges are in play, and measurement decides between them. D1's gates do not depend on the bridge, so
both paths stand on the same results. This map follows each path across the framework. If one path reaches
a wall, the other is picked up from here.

| | **P2: a mode turns at the rate it settles** | **P2′: the same stencil, read both ways** |
|---|---|---|
| **defined for** | Every positive kernel: free modes, the clock, interacting fields. | Quadratic stencils, through their shared symbol, sin(ωτ₀/2) = sinh(Eτ₀/2). Not yet defined for the clock. The moving form of the framework's own cosine stencil on a circle is not a unitary step: its Fourier weights are J_l(I), which fall off with l. |
| **rates at high energy** | (2/τ₀) arcsinh(τ₀ω_k/2): slower than light. | (2/τ₀) arcsin(τ₀ω_k/2): faster than light. |
| **the ceiling E₀/2** | Survives as aliasing. A rate above half a turn per tick cannot be told apart from a slower one. On the clock, every mode turns, and modes alias from l = 2 at I = 0.5, and from l = 15 at I = 32. | A hard edge. No mode turns faster, and modes beyond k = 2/ℓ₀ settle but do not turn. On the clock, applied mode by mode, only modes with \|l\| ≲ √(3.5 I) turn: \|l\| ≤ 1 at I = 0.5, ≤ 10 at I = 32. |
| **unitarity (R4)** | On every state. | Only below the edge. It needs the minimum length to remove the rest (D6), and a further construction for the clock. |
| **size of Lorentz violation** | Of order (Eτ₀)², about 4 × 10⁻⁴⁴ at 1 MeV. | The same size, with the opposite sign. |
| **D2: one law** | Settling is the one law, and moving is its rates turning. | One stencil with two readings, unified by the shared symbol. |
| **D3: space** | No signal outruns light, at any wavelength. | Short-wavelength signals outrun light near the edge. |
| **S1: cosmic rays** | The ceiling comes from a nucleus shedding a nucleon on its own (`s1_p2_thresholds.py`, which reproduces Saveliev et al.'s published bounds to within 13%). The ceilings are ⁴He 1.1 × 10¹⁹, ¹²C 2.1 × 10¹⁹, ¹⁴N 2.3 × 10¹⁹, ¹⁶O 2.4 × 10¹⁹, ²⁸Si 3.3 × 10¹⁹ and ⁵⁶Fe 4.7 × 10¹⁹ eV. Protons do not break up, but photopion production on the microwave background never opens: it would need photons of at least 0.030 eV, which is 126 kT. Protons have no ceiling: they neither radiate nor break up. There is no GZK cut, though, and a pure-proton spectrum fit that assumes one excludes P2 (Maccione et al., arXiv:0902.1756). **P2 predicts a light top: above about 5 × 10¹⁹ eV only protons arrive** (7.5 × 10¹⁹ eV at the top of κ's range), or nuclei heavier than iron. | The ceiling comes from vacuum Cherenkov radiation: A × 3.0 × 10¹⁸ eV. Pure protons are excluded by 5.7 orders, and iron at 10²⁰ eV is allowed. **P2′ survives only if the top of the spectrum is heavy.** Two events above 2 × 10²⁰ eV exceed even iron's ceiling at their stated energies. |
| **S2: light** | Light does not split. No photon-sector prediction yet. | Light splits above 1.41 × 10¹⁷ eV. |
| **S3: decoherence** | Unchanged (a low-energy effect). | Unchanged. |
| **D6: packets** | No edge to supply. | The minimum length must remove the modes beyond k = 2/ℓ₀. |
| **D8: light** | Its waves slow at high energy. | Its waves speed up at high energy. |
| **D9: the three numbers** | The fermion-stencil question returns with the opposite sign; not worked out. | As in D9. |
| **D4, D5, D7, D10, D11** | No difference found yet. | No difference found yet. |

**Where the sky stands.** Both bridges' ceilings are now this framework's own computation. Each
reproduces the published bounds of its sign as its control.

| nucleus | ⁴He | ¹²C | ¹⁴N | ¹⁶O | ²⁸Si | ⁵⁶Fe |
|---|---|---|---|---|---|---|
| P2 ceiling (break-up), eV | 1.1 × 10¹⁹ | 2.1 × 10¹⁹ | 2.3 × 10¹⁹ | 2.4 × 10¹⁹ | 3.3 × 10¹⁹ | 4.7 × 10¹⁹ |
| P2′ ceiling (vacuum Cherenkov), eV | 1.2 × 10¹⁹ | 3.6 × 10¹⁹ | 4.2 × 10¹⁹ | 4.8 × 10¹⁹ | 8.5 × 10¹⁹ | 1.7 × 10²⁰ |

The bridges nearly agree for helium and part by 3.6 times for iron.

**Result (22 November 2026): the sky has refuted P2 at the stated values, and P2′ survives** (S1). The path
continues on P2′. P2 stays on record, with its escape stated (κ ≥ 11, or s ≲ 1/11), so it can be picked up
again if κ or s is ever derived to that size.

**The two bridges predict opposite compositions at the top.** P2′ needs a heavy top: above
8.5 × 10¹⁹ eV, iron is the only common nucleus that survives. P2 needs a light one: above 4.7 × 10¹⁹ eV,
only protons survive. The single events above 2 × 10²⁰ eV (Fly's Eye, 1991; Telescope Array, 2021) are
allowed under P2 if they are protons. Under P2′ they exceed even iron's ceiling at their stated energies.
So each bridge is pressed from a different side. P2′ is pressed by the Telescope Array's reading of its
highest-energy data as light. P2 is pressed by the Pierre Auger Observatory's finding that the mix grows
heavier with energy, and by spectrum fits that assume a GZK cut on protons. *(Corrected 22 November 2026:
an earlier version of this paragraph said the sky leaned harder against P2, overlooking that protons have
no ceiling under P2.)*

Both bridges assume that once the process opens it is fast; that assumption is imported and its rate is
not computed. The comparison with composition data has not been made for either bridge. This bears on a
live question, so it carries the most scepticism of anything here.

---

## What the framework owes itself — most fundamental first

Each derivation mostly relies on the ones above it.

| | derivation | why it sits here |
|---|---|---|
| D1 | The quantum rules | Both laws, reflection positivity and the integer count are all stated within them. Everything else is set up inside them. |
| D2 | Settling and moving: one law | This is what the turning does. Everything below is either a solution of it or a process it drives. |
| D3 | Space, from the syncing of clocks *(closed 25 November 2026, tied to A3)* | Syncing is the dynamics at work. Everything spatial (the flow, the minimum length, wrapping, transverse polarization) is stated on space. |
| A3 | The selector: where its vacuum is three-dimensional *(check, added 25 November 2026)* | D3's three is the vacuum's dimension, which the selector sets, so D3 rests on it. D6's wrapping and D8's field strength also depend on which vacuum the selector gives. |
| D4 | Gravity's flow | Needs space and the law. Its source is any concentration of turning, not necessarily a lasting packet. |
| D5 | Why the count is so large | The age in ticks and Λ depend on cosmic dynamics and on how the tick ties to gravity. |
| D6 | What makes a packet last | Needs the law, space and the minimum length. |
| D7 | Why packets turn slowly | Needs packets. |
| D8 | Light, and what it couples to | A transverse mode needs space, and its sources are packets. |
| D9 | The three numbers the sky tests rest on | κ comes from gravity's strength. The fermion stencil and the compositeness factor s come from what packets are. |
| D10 | Why the imprints in one present agree | Imprints are records, and records are lasting structures. |
| D11 | The flip | Needs a packet that locks its turning to its spatial rotation. |

The order of D1 and D2 is a judgment call. The quantum rules come first because they are currently used
as the setting, and both laws are written in them. If the rules are ever derived from the turning, the law
moves ahead of them.

### D1. The quantum rules *(derivation, or a stated axiom)*

**Question.** The quantum rules are used, not derived. The whole numbers of the turning and the blurred
reading of the cycle are statements made once the rules are in place; they do not produce them. Ticking
time bounds energy, but it does not make energy come in steps.

**In hand.** The count N = −i∂_θ has integer spectrum by single-valuedness. A covariant measure over the
phase resolves the identity to ≤ 6 × 10⁻¹⁵ (`povm_identity_check.py`). Both presuppose the rules.

**Tried (working notes).** Four routes, each of which assumed a rule before deriving it:
- Compactness alone. A classical clock on a circle can turn at any rate; whole-number steps need a
  wavefunction on the circle, which is the rule itself.
- The fluid (Madelung) form of the wave equation, with the quantum term drawn from settling. Settling
  does not conserve probability (`tftq1_derive_q.py`).
- The rotation into imaginary time, read as forced by a compact time. Time is no longer compact.
- Quantising a wrapping sector. The rules were applied to it, not derived from it.

None of these used the tick, and none let the turning fluctuate.

**Route 1 — run 22 November 2026: PASS, as a reduction.** The route is a turning that jitters at each
tick ([`preregs/D1_prereg.md`](preregs/D1_prereg.md); [`code/d1_jitter.py`](code/d1_jitter.py), output
[`code/d1_jitter_out.txt`](code/d1_jitter_out.txt)). The quantum rules rest on two posits. **P1:** the
turning jitters by one radian of action at each tick, a classical random walk with no wavefunction in it.
**A bridge:** from settling rates to rates of turning.
- From P1, with no quantum rule assumed:
  - a positive inner product: the kernel is positive to machine precision;
  - rates in steps: a jittering clock settles at discrete rates, measured within 3σ of −ln[I_l(I)/I_0(I)]
    for l = 1, 2, 3, tending to the rotor's l²/2I;
  - probabilities as squares: the displacement at a tick follows ψ₀², not ψ₀ (Kolmogorov–Smirnov
    p = 0.14 and 0.59 against ψ₀²; ψ₀ rejected).
- Each mode turning at its rate enters through the bridge. It is not derived, so D1 is *reduced*, not
  *derived*.

Measurement has now chosen between the two bridges. **P2**, the reflection-positive step, is refuted by
S1 at the stated values. **P2′**, the moving law's step, survives, so the path continues on it. What P2′
still owes is listed in *The two bridges, mapped*:
- unitarity only below the edge, which needs the minimum length (D6);
- no unitary moving step yet for the clock;
- the published essay's unitarity argument is P2's, and changing it is V. Luna's decision.

Three qualifications are on record:
- Under D2's posit P3 (only what turns is present), the clock keeps only the modes that turn,
  |l| ≲ √(3.5 I). D1's conclusions hold on those modes.
- The square arises at a tick weighted by the stretch of ticks on *both* sides. A forward-only weighting,
  read at its latest tick, gives ψ₀, which measurement rejects. The present's statistics are set as if by
  the past and the future alike.
- Only the slowest mode at one tick is covered. Probabilities for other states and other measurements are
  not.
- The jitter's size, one radian, is set, not derived.

The first run failed on two errors in the script and one fluctuation, all diagnosed; both runs are kept in
the script's header.

**Would settle it.** One of two things. Either a derivation with no step that assumes the rules, or an
axiom that states them as the setting of the framework and is labelled *assumed*. In the essay's words:
"either a derivation of the quantum rules from the turning itself, or an honest admission that they are
the setting of this picture and not its consequence."

### D2. Settling and moving: two laws, not yet one *(derivation)*

**Question.** The field follows two principles. One governs settling: the coherence functional
∫|∇θ|² d³x, first order, which behaves like heat spreading out and loses information. The other governs
moving as a wave: the Lorentzian action, second order and conservative. The rotation into imaginary time
used to bridge them. With it gone, neither is derived from the other, and a monism with two laws is not
yet a full monism.

**In hand.**
- Reflection positivity makes the one-tick transfer operator T of the settling (Euclidean) form of the
  stencil positive, and H = −ln(T)/τ₀ self-adjoint (`q1415b_rp.py`, `q1415c_rp_fix.py`). Under the
  settling principle alone, the norm falls from 1.000 to 0.894 (`tftq1_derive_q.py`).
- **The two laws already disagree on the tick lattice (22 November 2026).** The step that reflection
  positivity supplies has rates (2/τ₀) arcsinh(τ₀ω_k/2), the gap `q1415b_rp.py` measures to 4.4 × 10⁻¹⁶.
  The moving law's three-point stencil has rates (2/τ₀) arcsin(τ₀ω_k/2). The two agree at long
  wavelengths and differ at order (ω_kτ₀)², with equal size and opposite sign. The settling step is slower
  than light at high energy and has a real rate at every wavelength. The moving step is faster than light,
  has the ceiling, and has no real rate beyond k = 2/ℓ₀. The essay's argument that probabilities add up
  uses the first; its thresholds (S1, S2) use the second. Both are kept in play (as bridges P2 and P2′ in
  D1), and the published essay stays as it is until its predictions are verified or falsified.

**A route not yet tried** (a suggestion, not a result). The transfer operator itself may be the bridge.
T is positive, and its repeated powers relax any state toward the lowest one without conserving
probability, which is how settling behaves. If repeated application of T reproduces the settling
principle's flow at long wavelengths, both laws come from one operator: T for settling, and
H = −ln(T)/τ₀ for moving. That would make the arcsinh rates the physical ones, which is bridge P2 in D1.

**Would settle it.** One principle from which both laws follow, or one law derived from the other,
checked against both, with one step per tick.

**Route 1, run 23 November 2026: FAIL, as registered.** The route was settling as the moving stencil's
regime beyond the edge ([prereg](preregs/D2_prereg.md), [`code/d2_one_law.py`](code/d2_one_law.py)).
- Below the edge each mode turns. Beyond it, each mode is pinned at half a turn per tick and decays or grows
  by e^E per tick.
- The decaying branch carries settling's signatures: finer structure decays faster, fields that differ only
  there become indistinguishable, and only that part's norm falls. All three hold to 10⁻⁴⁷ at 60 digits.
  But the branch is unstable, and persists only if chosen again at every tick, which is an arrow put in by
  hand.
- Under the framework's two-sided present, no nonzero mode beyond the edge is allowed at all. Structure
  finer than the tick allows is **excluded, not settled**.
- The recorded long-wavelength settling (0.894) is not reproduced: the stencil keeps 0.999999989. No Study II
  result needs it.
- **What it yields:** the one law, read with a two-sided present, admits no wavelength shorter than πℓ₀.
  That is a minimum length for D6, shown for the linear stencil.
**Route 2, run 23 November 2026: REDUCED, as registered.** One stencil, two readings
([prereg](preregs/D2_route2_prereg.md), [`code/d2_two_readings.py`](code/d2_two_readings.py)).
- **Settling is the stencil's weight reading**, with D1's jitter. Finer structure settles faster at every
  wavelength, and two histories forget their difference at the settling rate (measured to 10⁻⁴).
- **Moving is its phase reading.** Below the edge P2′ maps one reading exactly onto the other.
- **Beyond the edge they disagree.** The weight reading lets those modes fluctuate, and in three dimensions
  without bound; the moving reading allows none.
- **The reconciliation is a posit, P3: only what turns is present.** P3 contradicts no D1, S1 or S2 result.
  On D1's clock it keeps only |l| ≲ √(3.5 I).
- **So D2 is reduced to two posits, P2′ and P3, and settling is not a second law.** The published
  heat-flow settling principle (rates ∝ k²) would be replaced by the weight reading (rates ∝ |k| at long
  wavelength). Nothing in Study II needs the heat-flow form. **That replacement is V. Luna's decision.**
- **By-product:** under P3 the weight reading's fluctuation at a point is finite. The minimum length acts as
  the framework's own cutoff on the finest structure (linear field).

### D3. Space, from the syncing of clocks *(derivation — **closed 25 November 2026**, tied to the selector A3; see *Answered*)*

**Question.** Here space is time spread out: the distance between two places is how readily their clocks
fall into step. That has to be built. Separations, and three dimensions, must be drawn from the turning,
not assumed.

**The framework's own picture.** There are three levels. The turning itself has no separations: it is not
made of parts at distances, and asking for distances between its parts would change what it is. Above
some threshold, turning shows up as points in space, and those points are what have separations. Three
dimensions come from the interaction of those points.

**In hand.** Nothing yet in this study. Every calculation in the essay assumes space rather than
constructing it.

**Tried (working notes).** The relation dℓ = ħ dθ/p between phase and length gives a wavelength. That is
plausibly the extent of one point, not the separation between two. The merging of two beats into one
stalled in a model that had nowhere to shed the difference between them. Every route to the number three
produced the structure it put in: a circle gave a circle, a line a line, and the field's internal symmetry
its own three.

**Would settle it.** A construction in which separations between points come out of the turning, behave as
a distance (symmetric, obeying the triangle inequality), and add up to three dimensions that were not an
input.

**Route 1 — run 23 November 2026: FAIL.** The route was syncing among clocks with no prior relations
([prereg](preregs/D3_prereg.md), [`code/d3_syncing.py`](code/d3_syncing.py)). Each clock turns at its own
rate, settles toward the others with D2's weight reading, and jitters.
- **The old stall is lifted.** With the jitter as the place to shed the difference, two clocks fall into
  step (|⟨e^{iφ}⟩| = 0.957 at equal rates).
- **Syncing defines a distance.** d_ij = −ln|⟨e^{i(θ_i−θ_j)}⟩| passes the triangle inequality in every test.
- **But it measures only what clocks differ in, and builds no space.** Twin clocks are indistinguishable,
  and rates are the only difference. Through the common field the clocks form a hub rather than a space:
  9, 7 and 35 significant dimensions under scaling, and a correlation dimension that moves with the
  parameters.
- **What this locates.** Three dimensions need either three independent intrinsic differences between
  clocks, or relations that come before syncing. The present field's state space, S¹ × S², has three
  dimensions. *(This entry first said its S² part "syncs away"; that was unmeasured. Route 2 measured it,
  below, and it wanders.)*

**Routes 2 and 3, run 23 November 2026: both FAIL.** V. Luna asked for both, "to learn from any failures".
- **Route 2, orientation as a second difference** ([prereg](preregs/D3_route2_prereg.md),
  [`code/d3_orientation.py`](code/d3_orientation.py)).
  - *Free:* the orientation neither aligns nor persists. It wanders, so it carries no lasting difference.
  - *Pinned:* the syncing measure picks up a correlation dimension near 3 (one rate plus two angles), but it
    is not a metric, because opposite orientations have zero overlap, and it does not embed in three
    dimensions.
- **Route 3, resonance** ([prereg](preregs/D3_route3_prereg.md), [`code/d3_resonance.py`](code/d3_resonance.py)).
  With the framework's own first-harmonic coupling, **no pair locks at any p:q other than 1:1**, out of 7,140
  at every setting. So resonance between clocks does not arise from this coupling. If it exists, it has to
  come from elsewhere, for instance from harmonics that the field's nonlinear potential would add, which has
  not been tested.
- **Routes 4, 5 and 6, run 23 November 2026: all FAIL.** V. Luna's rule is to let the data decide and to
  find out why each route fails ([prereg](preregs/D3_routes456_prereg.md)).
  - **Route 4, resonance from the field's amplitude** ([`code/d3_amplitude.py`](code/d3_amplitude.py)). No p:q
    locking appeared. A soft amplitude *dies* under the coupling: the clocks stop turning. A stiff one
    behaves like a phase and locks only 1:1. The window between them is untested.
  - **Route 5, the threshold** ([`code/d3_threshold.py`](code/d3_threshold.py)). The threshold is real and
    sharp, at the predicted coupling. But a population with no prior relations condenses into **one** point.
  - **Route 6, relations grown from history** ([`code/d3_relational.py`](code/d3_relational.py)). The
    geometry is not three-dimensional. *(Corrected the same day: its "13–18 points" were an artefact of the
    cluster count. Rates only 8 × 10⁻⁴ apart chain together with no locking at all, and the same rates with no
    coupling give 17–21 "points". "The first many-point route" is withdrawn.)*
- **What the three routes together show:**
  - with D2's settling, clocks do fall into step;
  - a syncing distance can be no richer than what the clocks differ in;
  - the free orientation carries no lasting difference;
  - three given differences reproduce the right scaling, but not a metric space;
  - the native coupling gives no resonance.
- **Routes 7, 8 and 9, run 23 November 2026** ([prereg](preregs/D3_routes789_prereg.md)). A method correction
  came first. Routes 1–6 measured distance with |⟨e^{iΔθ}⟩|, which is **blind to polarity**: two clocks
  locked half a turn apart counted as identical. V. Luna pointed this out: "If one clock points at π at the
  same rate as another that points at 2π they are different even though they are in sync." From route 7 on,
  the distance is the polarity-aware chord √(2 − 2 Re⟨e^{iΔθ}⟩), which is always a Euclidean metric.
  - **Route 7, identical clocks with grown relations** ([`code/d3_polarity.py`](code/d3_polarity.py)). With
    **no labels at all**, the clocks split into **two groups locked in anti-step** at every setting. Links
    are +0.987 within each group and −0.987 between them, and every relation persists through all 20 time
    batches. **Polarity is real, persistent and relational:** the first difference in the programme that no
    label supplies. But two points of opposite polarity make one dimension, not three.
  - **Route 9, polarity elsewhere.** Without grown links there is none: with fixed attractive links, 0 of
    3,911 locked pairs are in anti-step. With spread rates at this coupling, nothing locks.
  - **Route 8, the amplitude window** ([`code/d3_window.py`](code/d3_window.py)). Every setting dies. A clock's
    amplitude settles at |ψ|² ≈ 1 − K/λ, so a clock survives only if λ > K, and the window tested sat on
    that line. Only 1 < λ/K < 1.67 remains untested.
- **What all six routes show:** every structure built so far is organised by the clocks' rates, a single
  number. That includes the hubs, the single point, the rate-band points and even the grown relations.
  Three dimensions need differences or relations that the rates do not dictate, and no native source of
  one has been found yet. **Route 7 changes this:** grown relations between identical clocks do create a
  difference no label gives, polarity, but it is two-valued, one ℤ₂.
- **Routes 10 and 11, run 23 November 2026** ([prereg](preregs/D3_routes10_11_prereg.md)).
  - **Route 10, polarity on the full clock (phase and orientation)** ([`code/d3_handedness.py`](code/d3_handedness.py)).
    The orientations always collapse onto one axis, so three axes never form. The reason: links settle at
    ±1, so nothing holds two clocks at right angles. But with three-quarters of the vacuum in its
    orientation part, the clocks form **four groups**, one for each pair of phase sign and orientation sign,
    and the geometry is **two-dimensional**. The overlap separates into two independent sign terms. **The
    dimension equals the number of independent polarities the clock's state can carry.** This clock carries
    at most two: one dimension when its two flips coincide or have no overlap, two when they are distinct.
  - **Route 11, the surviving amplitude window** ([`code/d3_window2.py`](code/d3_window2.py)). The clocks are
    alive at exactly the amplitudes |ψ|² = 1 − K/λ predicts, and still no pair locks at any p:q other than
    1:1. Resonance from the native coupling is closed in every form tested.
- **Routes 12 and 13, run 23 November 2026** ([prereg](preregs/D3_routes12_13_prereg.md),
  [`code/d3_third_polarity.py`](code/d3_third_polarity.py)).
  - **Route 12, frame clocks.** Grown links select the frame's own three-way polarity, the Klein relation
    (overlap −1/3 between groups), natively. But only two or three of its four frames formed, so the rank
    reached 2, not the tetrahedron's 3.
  - **Route 13, the full matrix.** With nothing pinned, it gives one polarity. Pinning components in a stated
    potential either fails to hold the signs (13b) or gives an unexplained rank 3 that only partly persists
    (13c).
- **Route 14, gravitational depth** (V. Luna's idea, run 23 November 2026; [prereg](preregs/D3_route14_prereg.md),
  [`code/d3_gravity.py`](code/d3_gravity.py)). Gravity is a rate, so a clock's turning was slowed by how much
  turning it is synced with. This makes the rates relational. But because grown links are all-or-none,
  **depth takes one value per group**. It labels the groups rather than grading the separations between
  clocks, and it shifts the distances between groups only slightly. Strong depth makes unequal groups drift
  apart and regroup until they are equal in size, or it destabilises the relations altogether. No continuum
  appears.
- **Routes 15 and 16, run 24 November 2026** ([prereg](preregs/D3_routes15_16_prereg.md),
  [`code/d3_graded_klein.py`](code/d3_graded_klein.py)).
  - **Route 15, graded relations.** Just above the threshold, locking strengths are graded, and the clocks'
    locked offsets trace a persistent **one-dimensional continuum**: the first continuum in the programme.
    But it is the rate line again, since each offset is set by the clock's own rate. Gravitational depth
    compresses this rather than adding a direction.
  - **Route 16, the Klein tetrahedron.** Placed at the four Klein frames, the tetrahedron is **stable** at
    J = 0.3: four groups, rank 3 with three equal directions, persistent, even when the links regrow from zero.
    At J = 0.1 it melts. So the frame vacuum has a stable, isotropic **three-direction skeleton**. Random
    histories have not yet reached it (route 12).
  - **What the two point to together.** A continuum's dimension follows the clocks' differences (the lemma),
    and a frame's turning is about an axis: its rate is a **vector** with three components, not one number.
    Frame clocks whose rates differ as vectors could grade a continuum in three directions around the
    skeleton. Untested. The three would be tied to the frame's three rotation generators, which is the field's
    form.
- **Routes 17, 18 and 19, run 24 November 2026** ([prereg](preregs/D3_routes17_19_prereg.md)).
  - **Route 18, the tetrahedron's basin** ([`code/d3_basin_stack.py`](code/d3_basin_stack.py)). From random
    frames and links starting at zero, **half the histories (6 of 12) reach all four Klein corners**, an
    isotropic three-direction skeleton. The rest reach three. So the frame vacuum's skeleton **forms on its
    own**. It is still corners, not a continuum.
  - **Route 17, frame clocks with vector rates** ([`code/d3_vector_rates.py`](code/d3_vector_rates.py)). FAIL by
    the registered rule: strong synchronisation and the jitter swamp the counted rank. *Post hoc, not counted:*
    vector rates show three directions above the jitter floor, and scalar rates one.
  - **Route 19, stacked sheets** (V. Luna's question). The one-dimensional sheets form: inside each polarity
    group, the clocks' offsets track their rates almost exactly. But with spread rates the relations
    *between* sheets do not persist, and the stack collapses. A held stack would still be graded in one
    direction only, because the spacing between sheets is discrete.
- **Routes 20 and 21, run 24 November 2026** ([prereg](preregs/D3_routes20_21_prereg.md),
  [`code/d3_vector_floor.py`](code/d3_vector_floor.py)).
  - **Route 20: PASS, tied to the frame.** Frame clocks that turn about axes spread in every direction, partly
    synchronised, give a **three-dimensional graded continuum** of separations: three directions above the
    jitter, and a continuum dimension matching a calibrated three-dimensional ball. Clocks turning about a
    single axis give one dimension. No positions enter anywhere: the separations come from syncing alone.
    **The three is the frame's own**: SO(3) has three rotation directions, and the continuum follows the spread
    of the clocks' rotation axes. SO(3) is the vacuum of the trace-penalising variant, not of the present
    field form, whose S¹ × S² gave at most two.
  - **Route 21: SKELETON.** With grown links, the four Klein corners form, and the clocks inside them are
    graded by rate, but too weakly against the jitter to count.
- **Status of D3 (24 November 2026).** Syncing builds three graded, metric dimensions if the clocks are frames
  turning about spread axes. By this entry's criterion, three dimensions "that were not an input", the result
  is *tied*: the three traces to the frame vacuum's rotation group. Whether that closes D3 is V. Luna's
  decision. **He decided it does not** (24 November 2026): "Let's find out what we can about these frames."

- **Routes 22, 23 and 24, run 24 November 2026: what the frames are**
  ([prereg](preregs/D3_routes22_24_prereg.md), [`code/d3_frames.py`](code/d3_frames.py)).
  - **Route 22: the frame's three survive its own motion.** Moving as the frame variant says they should, as
    precessing flat-disk tops, the clocks still give a three-dimensional continuum at both settings.
  - **Route 23: the untwisted clock falls into a trap.** The present form's S¹ × S² clock never forms one
    synchronised cloud. A random history freezes into two groups, the second being the **double flip**: phase
    turned half a cycle *and* direction reversed. The product's overlap scores that 2f − 1, which is positive
    whenever the direction carries more than half the weight (f = 0.75 here), and holds it in place. So the
    twist could not be tested as registered. The double flip is V. Luna's polarity appearing on its own: two
    clocks in sync, half a cycle apart, and different.
  - **Route 24: without a selector, more than three** (*post hoc, not counted*). The registered rule leaves it
    unresolved, but at least six directions stand above the jitter, and the continuum's dimension exceeds a
    ball's.
  - **What this points to.** If the vacuum's dimension sets space's, then the choice of selector, which also
    decides which integer a lasting packet can carry (D6), would set space's three as well. That is a pointer,
    not a result.
- **Routes 25, 26 and 27, run 24 November 2026** ([prereg](preregs/D3_routes25_27_prereg.md),
  [`code/d3_frames2.py`](code/d3_frames2.py)).
  - **The frame is the clean case.** Frames give exactly three directions, whether their mean state is still
    or moving. The clocks' rates explain the whole signal, with nothing left over.
  - **The hypothesis "space's dimension = the vacuum's dimension" is refuted.** Without a selector, a
    five-dimensional vacuum gives six directions even when its mean state is held still. The untwisted
    clock, from a random start at f = 0.4, gives four on a three-dimensional vacuum. (At f = 0.75 it could
    not hold one locked cloud, so that arm is unresolved.) *Post hoc, not counted:* every resolved count
    equals the number of independent rates the clock carries: 3 for frames, 4 for the untwisted clock, 6 for
    no selector. For a frame, that number and its vacuum's dimension coincide.
  - **The double flip is a real trap.** It is stable exactly when the direction carries more than half the
    weight, as the algebra said. It lasts as long as syncing itself does. Above that weight, 23 of 24 random
    histories fall into it; at or below it, none do. The untwisted clock, weighted toward its direction,
    splits itself into two sheets that differ only by the double flip. Frames, from random starts, form one
    cloud.
- **Routes 28, 29 and 30, run 24 November 2026** ([prereg](preregs/D3_routes28_30_prereg.md),
  [`code/d3_frames3.py`](code/d3_frames3.py)).
  - **The native rigid body gives three, in every condition tried.** A frame moving as a rigid body (a flat
    disk whose spin is part of its angular momentum) gives exactly three directions. That holds held still,
    turning, and even when its mean axis wandered over every direction. The clocks' rates explain the whole
    signal, with nothing left over.
  - **A frame whose spin varies on its own** gives a fourth direction when its axis moves. Held still, it sits
    at the threshold: three at one setting, four at the other.
  - **The untwisted clock gives four even held still.** The linear theory, which predicted three, fails there
    by the registered rule. So does the rate-number rule elsewhere, so neither rule is supported.
  - *Post hoc, not counted:* in every clock that has an inert combination, the extra direction grows with
    how far the population's mean state wandered during the run (rank correlation 0.93 over 15 arms). By that
    reading, the "still" arms were never fully still. The native rigid body is the one clock with no extra
    direction at any wander.
- **Routes 31 and 32, run 24 November 2026** ([prereg](preregs/D3_routes31_32_prereg.md),
  [`code/d3_frames4.py`](code/d3_frames4.py)).
  - **The native rigid body's three is robust.** In 18 more runs it gave exactly three every time: more
    seeds, twice the clocks, stronger rates, more jitter, still and moving.
  - **The wander test did not work as designed.** The registered rule reads REFUTED, but the cause is the
    test itself.
    - A population turned about a tilted axis swings its own mean axis onto the turning axis, where the
      turning no longer moves it. So the wander I tried to set never happened.
    - The native rigid body's axis, by contrast, wanders fully under jitter whatever the tilt.
    - Where the wander did take, the extra direction grew twelvefold, as the mechanism predicts.
    - The mechanism itself remains untested for the untwisted and no-selector clocks.
- **Routes 33 and 34, run 25 November 2026** ([prereg](preregs/D3_routes33_34_prereg.md),
  [`code/d3_frames5.py`](code/d3_frames5.py)).
  - **The wander mechanism is confirmed.** This time the turning axis moved, so populations could not settle
    onto it, and the set wander held.
    - In every clock with an inert combination, the extra direction grew 8 to 19 times from no wander to full
      wander.
    - **With no wander, each clock's continuum had exactly its vacuum's dimension:** three for the untwisted
      clock, five for the no-selector clock.
    - The rule the data now support: **a still population's continuum has its vacuum's dimension; wander adds
      one direction for each inert combination.**
    - The native rigid body has no inert combination, which is why its three never moved.
  - **The native body's instability splits in two.** Without jitter it comes from the discrete step: it
    disappears at a finer step or a slower rate. With jitter, the axis still wanders at the finest step.
    Either way, its count stays at three.
  - *Post hoc, not counted:* the untwisted clock's overlap is exactly the present form's own overlap. Its
    weight f, the share of the clock in its direction, was always treated as a setting (0.5, 0.75, 1). But
    the present form's recorded vacuum fixes it at **f ≈ 0.36**, below one half, where the double-flip trap
    cannot form. That value was never run.
- **Route 35, run 25 November 2026: the frame variant with its own coupling** ([prereg](preregs/D3_route35_prereg.md),
  [`code/d3_frames6.py`](code/d3_frames6.py)).
  - **The three survives.** With the coupling the frame variant's field actually has, frames moving as rigid
    bodies give a clean three in 6 of 6 runs, and the graded continuum gives three in 4 of 4.
  - **The skeleton does not.** Under the field's own coupling, every one of 12 histories grows exactly two
    opposite corners, half a spin apart: one polarity, along one line.
    - Route 18's four-cornered tetrahedron belonged to the simplified coupling, not to the field.
    - The one polarity the field grows is the clock half a cycle apart, which is V. Luna's polarity.
- **Route 36, run 25 November 2026: the present form with its own coupling** ([prereg](preregs/D3_route36_prereg.md),
  [`code/d3_present.py`](code/d3_present.py)).
  - **The present form gives three as well.** At the weight its own vacuum fixes (f ≈ 0.36):
    - random histories never fall into the double flip;
    - a still population gives exactly three directions;
    - from random starts, a population turned together settles onto the turning axis, becomes still, and
      gives three.
  - **The difference from the frame variant is robustness.** The present form's clock turns about its own
    direction without changing, an inert combination. So when its mean direction wanders, a fourth direction
    appears. The frame variant's rigid body gives three at any wander.
  - **A caveat found on the way.** At 6 of 12 coupling values scanned, the present form's vacuum has no
    direction part at all; it is the circle alone. Its S¹ × S² exists only in part of the coupling range.
- **Status of D3 (25 November 2026).** With each branch's own coupling, both branches give three.
  - **The common reason:** a still population's continuum has its vacuum's dimension, and both selectors cut
    the field's five-dimensional vacuum to three. With no selector, it is five.
  - **So the three follows from the selector A3,** which is already in the spec. A3 itself is still an
    unearned input.
  - Whether that closes D3 is V. Luna's decision. **He closed it on 25 November 2026**, on this answer: space's
    three dimensions are the vacuum's dimension, set by the selector A3 on either branch. They are tied to A3,
    which is already in the spec, not brought in as a further input.
- **What route 7 points to.** One polarity gives two points along one line. Three independent polarities
  would put points at the ends of three axes. The clock's S² orientation has exactly three directions, and
  grown relations on it could anti-align orientations, a handedness. *(Tested by route 10: it gives two
  polarities and two dimensions, not three.)*
- **Where three would have to come from.** A third *independent* polarity. That means a clock state whose
  overlap has three separately flippable sign terms. The S¹ × S² vacuum has only two, because orientations
  collapse onto one axis. Candidates are a vacuum with a frame rather than a direction, such as the SO(3)
  of the trace-penalising variant, or the full 2 × 2 matrix. Both are untested.
- **Next path:** chosen now.

### A3. The selector: for which couplings is its vacuum three-dimensional? *(check — added 25 November 2026)*

**Question.** D3 closed on this answer: space's three dimensions are the vacuum's dimension, and the
selector A3 cuts the field's five-dimensional vacuum to three. That holds only where the selector's vacuum
*is* three-dimensional. The field's couplings are not fixed by the spec (λ is free). For which values of
them does each form of the selector give a three-dimensional vacuum?

**In hand.**
- **The present form (A3R) at λ = 0.20, μ⁴ = 0.30.** The vacuum is S¹ × S², with three zero modes and a
  direction weight f = 0.359 (`a3a_run.py`; route 36's G0 control).
- **The present form at λ = 0.** The vacuum is the circle alone, with one zero mode. *(Working notes: the
  present form's own study, a pre-committed count.)*
- **Route 36's scan** (`d3_present.py`, G0). The direction part is absent (f = 0, Ψ ∝ 𝟙) at λ = 0 and 0.1
  for μ⁴ = 0.15, 0.30 and 0.45, and at (λ, μ⁴) = (0.20, 0.45). Where it is present, f lies between 0.32 and
  0.44.
- **The frame variant (A3A) at λ = 0.20.** The vacuum is SO(3), with three zero modes (`a3a_run.py`). Other
  couplings are not yet mapped.
- **What follows.** The present form gives three only if λ lies above a threshold that depends on μ⁴, a
  condition on a free coupling. Below that threshold, a still population would show the circle's single
  dimension, by route 33's rule. *(That case has not been run.)*

**Would settle it.**
- For each selector, the vacuum's dimension, read as its zero-mode count, mapped over (λ, μ⁴), with the
  known controls: no selector gives 5, and the present form at λ = 0 gives 1.
- The boundary located.
- If the three holds only inside a region, that region is what D3 asks of the couplings: a range, stated as
  such, not a fitted value.

**Mapped, 26 November 2026** ([prereg](preregs/A3_prereg.md), [`code/a3_check.py`](code/a3_check.py), with the
upper edges located afterwards in [`code/a3_check_edges.py`](code/a3_check_edges.py)). The four controls
reproduce the record. Each selector has a **window in λ** where its vacuum is three-dimensional:

| | below the window | the window | above the window |
|---|---|---|---|
| present form, μ⁴ = 0.15 / 0.30 / 0.45 | the circle alone (one dimension) below λ = 0.129 / 0.174 / 0.223 | **S¹ × S²** | Ψ = 0 above λ = 0.351 / 0.424 / 0.516 |
| frame variant, any μ⁴ | a direction with a phase, e^{iα} n̂·σ⃗, below λ = 0.085 (also three-dimensional) | **the disc frame, SO(3)**, up to λ = 0.293 | Ψ = 0 above λ = 0.293 |

- **The frame variant's edges do not depend on μ⁴,** as the algebra said. Neither of its candidate states
  pays the selector's penalty. Its edges also follow in closed form: the upper one is 1 − 1/√2 = 0.2929, and the
  lower one is 0.0845, against 0.085 measured.
- **Above every window, the lowest-energy state is Ψ = 0.** The field does not settle into a turning state,
  so there is no vacuum clock. The registration had not foreseen this case; its shape labels missed it, and
  the upper edges were located after the run.
- **What D3 asks of the couplings.** For three dimensions, λ must sit inside the window of whichever selector
  the field has. For the frame variant's wander-proof three, it must lie between 0.085 and 0.293. The
  record's working point, λ = 0.20 and μ⁴ = 0.30, sits inside both windows.
- *Inference, not run:* below λ = 0.085 the frame variant's vacuum has an inert combination (a turn about its
  own direction changes nothing), so there its three would depend on stillness, as the present form's does.

### D4. The shape and strength of gravity's flow *(derivation)*

**Question.** Gravity is a rate: the rate of dilation and contraction toward a concentration of turning.
Clocks run slower further in. Contraction is an inward flow, not a shrinking of lengths: space stays flat
and everything is carried along. The shape and strength of that flow are still taken from observation,
not drawn from the turning.

**In hand.** With the flow v = √(2GM/r), the paths are exactly those of the Schwarzschild metric
(`flow1_phi_determines.py`: agreement to twelve decimals from 2 to 1000 Schwarzschild radii). Mercury's
perihelion advance comes out at 42.992″ per century (`verify_companion_math.py`, claim 6; the textbook
formula, a check). The size of the tick is read from the strength of gravity, G = κ ℓ₀c⁴/E₀, with κ set
to one.

**Would settle it.** A derivation of the flow from the field equation, with a concentration of turning as
its source and no profile inserted, whose orbits match the observed ones; Mercury's 43″ per century is
observed to about one part in ten thousand. Deriving the strength would also fix κ (D9).

**Tried.** A special acceleration scale for stars in galaxies; the field's own equation rules it out
(see *Answered*).

**V. Luna's reading (28 November 2026).** "I think length contraction is the same thing as time dilation, that's
why I always grouped them together. The slowing of clocks is due to the same tick rate for shorter distances."
- **The picture.** Space and time are made of cells, one minimum length by one tick, and light crosses one cell
  per tick.
- **Near a concentration of turning,** each cell is squeezed in space and stretched in time by the same factor.
  Locally nothing changes. Seen from far away, rulers there are shorter and ticks longer, by that one factor.
- **The record agrees,** provided the squeeze matches the dilation in each direction separately. That
  condition gives light bending its full value, which the working notes record (`GIJ0`: f·h = 1, γ = 1). If the
  dilation is equated with the shrinking of *volume* instead, light bends a third as much, which is ruled out.
- **Why routes 2–4 never saw dilation.** "Length" in the cell is not the syncing distance. Syncing contraction
  came with no slowing, because falling into step makes rates equal. The open question is the cell itself:
  its size near a concentration.

**Route 1, run 26 November 2026: does a concentration of turning slow the clocks around it?**
([prereg](preregs/D4_prereg.md), [`code/d4_rate.py`](code/d4_rate.py)). **FAIL.**
- **The question.** In this framework the clock is the field's local phase. So the route asked whether a
  concentration of turning makes that phase turn more slowly nearby, with a profile falling as 1/r, from the
  field's own equation with no profile inserted. It does not.
- **The amplitude.** Its response is short-ranged: it dies off within about 9 ℓ₀, the range of the field's
  massive amplitude.
- **The rates.** The differences that remain are a slow sloshing whose sign keeps changing. Inside the
  concentration it decays toward one shared rate, as syncing requires: two places turning at different rates
  would wind their phase difference up without limit.
- **Why.** The vacuum's massless modes are angles, and a static angle profile changes no rate. The field's own
  static response to a concentration of turning therefore cannot dilate clocks at long range.
- **Caveats.**
  - The registered run was too short to show the locking directly; a longer post hoc run shows the trend.
  - A small residue far out (r = 400) is unexplained.
- **A different path is needed.**

**Route 2, run 28 November 2026: gravity from syncing** ([prereg](preregs/D4_route2_prereg.md),
[`code/d4_sync.py`](code/d4_sync.py)). **FAIL.**
- **The question.** V. Luna's gravity is not quantum, so this route looked for it where D3 found space: in the
  syncing of clocks. It used D3's arena (disc clocks, the frame variant's own coupling) with a cluster of
  clocks added as a concentration of turning.
- **Pull, not slowing.** The cluster *pulls* each clock's tick toward its own, by the same amount at every
  syncing distance. A cluster turning at the population's own rate did not slow the clocks near it.
- **Why it fails.** Syncing is symmetric. It draws rates together; it does not slow them toward a
  concentration.
- **Caveat.** The disc clocks hardly tick on average, because their axes wander relative to their spin. So
  the test was weak.

**Route 2b, run 28 November 2026: the same test on clocks that hold their tick, with heat tracked**
([prereg](preregs/D4_route2b_prereg.md), [`code/d4_sync2.py`](code/d4_sync2.py)). **FAIL, as predicted.**
- **The ticks.** Locked clocks share one tick, which moves to the weighted mean of everyone's. Partly locked
  clocks are pulled toward the concentration's tick. In neither case are clocks near the concentration slowed.
- **Contraction does appear.** The concentration draws the clocks' syncing separations in, and when they are
  partly locked it draws them in more strongly near it.
- **Heat** (a readout only, at V. Luna's request). When the clocks are partly locked, those near the
  concentration and in it are cold, held in step. Those far out are hot, slipping, hotter even than without
  the concentration. The heat sits outside the region the concentration holds together.
- **Where D4 stands after three routes.** Syncing supplies gravity's **contraction** but not its
  **dilation**. It draws clocks in, but it draws their rates together rather than slowing them toward a
  concentration.
- **Route 3 (coupling through settling) was not registered.** The arena's coupling already is a settling
  step. The asymmetry it was meant to supply would need a lag, which "one present" rules out within a tick.

**Route 4, run 28 November 2026: contraction toward a concentration, with the selection controlled**
([prereg](preregs/D4_route4_prereg.md), [`code/d4_contraction_heat.py`](code/d4_contraction_heat.py)).
**PARTIAL.**
- **Universal.** Grouping clocks by their natural rate, fixed before the run, nearly every clock (96–100%) is
  drawn toward the concentration.
- **Graded only when weakly in step.** When the clocks are only weakly in step, nearer clocks are drawn in more
  strongly. When they are already largely in step, the draw is nearly even.

**The heat test, run 28 November 2026** ([prereg](preregs/heat_prereg.md), same runs). **Not general as
registered.**
- **The concentration itself is always cold.**
- **Whether its surroundings cool or heat depends on how much it holds.**
  - Holding few clocks, it heats everyone.
  - Holding some, it is cold near and hot far.
  - Holding nearly all, it cools everyone.
- *Read after the run, not registered:* heat sits wherever clocks slip against the concentration, and the
  boundary of what it holds moves outward as its hold strengthens. In the clearest case the heat rises with
  distance rather than peaking at an edge.
- This is a heat readout only; no interpretation in terms of electromagnetism is made.

**Routes 5 and 5b, run 28 November 2026: the cell's size near a concentration** ([prereg 5](preregs/D4_route5_prereg.md),
[prereg 5b](preregs/D4_route5b_prereg.md), [`code/d4_cell2.py`](code/d4_cell2.py)).
- **Route 5.** Its control failed, because the arrival-time measurement was too coarse, so it was re-run as
  route 5b.
- **In space, the cell is stretched, and only locally.** The field's lightest signals, its phase waves (light
  is not yet derived), cross a concentration *faster* than they cross empty vacuum. They arrive 1.1 and 1.8 ticks
  early. The effect fades within about 100 ℓ₀. This is the opposite of the squeeze in V. Luna's reading, and it
  matches the algebra: a concentration raises the field's amplitude, and that speeds its waves.
- **In time, it could not be read.** In a one-dimensional line, the concentration shifts the whole line's
  common rate, so the background never settled.
- **What it means.** The field's own dynamics do not squeeze the cell near a concentration. For the squeeze,
  something must slow the field's signals where turning is concentrated.

**Route 6, run 28 November 2026: both sizes of the cell, in three dimensions** ([prereg](preregs/D4_route6_prereg.md),
[`code/d4_cell3d.py`](code/d4_cell3d.py), diagnosed in [`code/d4_cell3d_diag.py`](code/d4_cell3d_diag.py)).
- **In time, the cell is unchanged.** Near a concentration the clocks keep their rate. Averaged over 16,000
  ticks the change is one part in 10⁸, and the short-window readings were snapshots of a background
  oscillation.
- **In space, there is a small delay, but not a resolved cell size.** A spherical signal passing through a
  small concentration is delayed about two-thirds of a tick at the centre, and the delay is then carried
  outward unchanged. But the signal's wavelength is longer than the concentration, so this is a scattering
  delay, not a reading of the cell inside it. Route 5b's planar crossing, through the same kind of
  concentration, made signals early.
- **V. Luna's identity therefore fails in the field as it stands.** The cell's time size does not change, and
  its space size changes only inside the concentration.
- **The four-derivative term (E₄) cannot help, by algebra.** It is built from commutators, and the clock's
  turning lives in the field's central phase, which commutes with everything. The turning drops out of it
  identically: commutators 3 × 10⁻¹⁵, against 4.4 for a control ([`code/d4_e4_check.py`](code/d4_e4_check.py)).
  So route 7 was not registered.

**Route 8, run 28 November 2026: V. Luna's identity as a stated posit** ([prereg](preregs/D4_route8_prereg.md),
[`code/d4_posit.py`](code/d4_posit.py)). **The posit stands, as ASSUMED, in one reading.**
- **The posit.** Near a concentration of turning, each cell is squeezed in space and stretched in time by one
  factor, in each direction separately. The factor's profile is the turning's Newtonian potential, and its
  strength is matched (D9's κ).
- **It survives only if the squeeze compounds,** each bit of nearby turning squeezing the cell by the same
  fraction. That reading reproduces light bending at the Sun (1.7505″), Cassini's radar-delay bound, Mercury's
  perihelion (42.98″ per century) and the clock redshift.
- **The other readings fail.**
  - A simple linear factor gives Mercury 50.1″ per century.
  - A factor shared across the three directions bends light only two-thirds as much.
- **Its pass is not a derivation.** The compounding form gives these results by its own algebra, so what the
  test settles is which reading of the identity measurement allows.
- **What remains open.** Deriving the factor from the turning.
- **Where it parts from the textbook geometry (post hoc).** In strong fields it has no horizon, and the shadow
  of its photon ring is 4.6% larger. Black-hole shadow measurements could test that.

**Route 9, run 28 November 2026: temporal inertia** ([prereg](preregs/D4_route9_prereg.md),
[`code/d4_inertia.py`](code/d4_inertia.py)). **FAIL as registered, but it is the first route in which a
concentration slows the clocks.**
- **The arena.** At V. Luna's suggestion, each clock carries its own turning and ticks at turning ÷ inertia.
  Its inertia grows with the density of turning it is in step with, like a skater pulling her arms in.
  Syncing passes turning between clocks.
- **The slowing.** A concentration then slows the clocks universally: nearly every clock, whatever its own
  rate, by about 1.5–3.5%.
- **No profile.** The slowing is the same near and far, because in this arena every clock is in step with the
  concentration alike.
- **Inertia not tied to density gives none of this.**
- **The form.** The slowing follows the skater's 1/(1 + κρ), not the compounding that route 8's posit needs.
  (After the run, not counted: as a cell factor that form would put Mercury at about 36″.)
- **Heat.** When syncing is weak, the concentration heats every clock about tenfold.
- **What it points to.** A local arena, where the density in step falls with distance. Two questions follow:
  whether the slowing then gains a profile, and whether the profile compounds from shell to shell.

**Route 10, run 28 November 2026: temporal inertia on a local lattice** ([prereg](preregs/D4_route10_prereg.md),
[`code/d4_inertia_local.py`](code/d4_inertia_local.py)). **FAIL: no profile at any setting.**
- **The arena.** Route 9's mechanism on a 32 × 32 × 32 lattice, each clock in step only with its six
  neighbours. The concentration is a central ball holding four times the turning per site.
- **Weakly coupled, the lattice is out of step.** The concentration's effect reaches only a few sites, and its
  sign depends on how strongly inertia grows with density. In the nearest miss the nearby clocks slow, and the
  slowing falls off over about six sites. But it does not fall smoothly, it reverses sign farther out, and it
  is exponential, not a power law.
- **Coupled more strongly, the lattice locks and shares one rate.**
  - At intermediate coupling the concentration slips against the lattice, and the whole lattice speeds up:
    the opposite of gravity's sign.
  - At strong coupling the whole lattice slows by about 1%, evenly: route 9's universal slowing again, now on a
    local lattice.
- **Form.** Where the readout can tell the two apart, it is the skater's 1/(1 + κρ) again, not compounding.
- **Heat sits where clocks slip.** In the locked lattice the concentration slips and is hot. The heat falls off
  with distance from it, still 2–3 times the control twelve sites out, although the tick does not change with
  distance.
- **What it shows (an inference, not a measurement).** A locked lattice shares one rate. So a slowing that falls
  with distance means neighbouring clocks that are never in step, by a graded amount, and syncing erases exactly
  that. The profile cannot come from syncing. It has to come from whatever sets each clock's inertia, and to
  give the observed 1/r, that has to be a 1/r sum of the turning around the clock. That is what route 8 posits.

### D5. Why the count is so large *(derivation)*

**Question.** The universe's age is about N = 3.22 × 10⁶⁰ ticks (`age_count.py`). The cosmological
constant in Planck units, 2.89 × 10⁻¹²², is 0.30/N². Why is the count so large?

**In hand.** The factor 0.30 is not a further match: it equals 3Ω_Λ(t₀H₀)²/2π, which is 0.299 with the
Planck 2018 values used. So Λ ≈ 1/N² restates the familiar fact that the energy of empty space is today
of the order of the squared expansion rate. Λ is constant and N grows, so the relation holds only in the
present epoch. That is the familiar "why now" coincidence, which this framework has to ask of the present.
Separately, deriving the tick other than from the strength of gravity turns out to be the same problem as
explaining Λ.

**Would settle it.** A derivation of N, of Λ, or of τ₀ independently of G, with no input adjusted.

### D6. What makes a packet last, and which kinds can *(derivation)*

**Question.** Matter is persistent packets of turning. The framework's criterion for lasting is that the
way the field wraps around a packet cannot be undone, and that the packet cannot shrink below the minimum
length ℓ₀ = cτ₀. Wrapping alone has turned out not to be enough, so a third clause is needed: a barrier
larger than the energy the packet has available to climb out of its wrapping. Does the field supply one,
and which packets can it hold?

**In hand.**
- The field takes values in M₂(ℂ), which is contractible. A wrapped configuration can therefore leave the
  vacuum manifold and unwind, which is why the third clause is required.
- An exact result: a string-like binding (a positive string tension) exists if and only if the loop
  e^{iα}Ψ₀ leaves the vacuum manifold, that is, if and only if the clock's turning is resisted. With the
  clock turning freely the barrier is ~10⁻¹⁵ and the energy grows only logarithmically with size, against
  +1.200 and linear growth for the earlier cosine selector (`a3a_theorem.py`; `q1419_supr.py`,
  `q1419b_sigma.py`). So whatever holds a packet together has to come from the wrapping, the minimum
  length and the barrier, not from a string.
- On the present form of the field the vacuum manifold is S¹ × S², and π₃ = ℤ is generated by a Hopf map
  of degree zero, so the baryon density vanishes pointwise (`q1416_pi3.py`, `q1416c_degree.py`). The kind
  of wrapping that would hold a proton is among those this form loses.
- A trace-penalising variant has vacuum manifold SO(3) and restores the baryon density (294 against
  10⁻⁷, `a3a_run.py`). Whether its packets last has not been tested.
- From D2 (23 November 2026): the moving stencil, read with a two-sided present, admits no wavelength
  shorter than πℓ₀ (`d2_one_law.py`, G4). This is the minimum-length clause shown for the linear field; it
  is not yet shown for a packet.

**Would settle it.** Take a form of the field that carries the proton's kind of wrapping. Measure the
barrier against the energy available to the packet, with a control row whose answer is already known. The
minimum length is physical, so the computation may not resolve structure finer than ℓ₀. The form of the
field is a stated choice (see the [README](README.md)), so this question includes which form, and the
choice is made by this criterion, not by fitting.

### D7. Why packets turn so slowly *(derivation)*

**Question.** Mass is a rate of cycling, and the tick is the fastest turning there is. Yet a proton turns
about 10¹⁹ times more slowly than the tick, and an electron nearly 10²³ times. Why those rates?

**In hand.** The framework has one rhythm of its own, the tick, and about four free dimensionless numbers.
The sensitivity is the obstacle: a factor of two in one coupling moves the hierarchy by about fifteen
orders, so an order-one estimate of a coupling cannot predict a rate.

**Tried (working notes), all closed:**
- A slow rate generated by the running of the field's own couplings: the sign is wrong for this field.
- A second breaking of symmetry: it needs a second field, and there is one field.
- Tunnelling between wrapping sectors: with the coupling free it accommodates any rate and predicts none.
  With the coupling induced by the tick it predicts about 0.3 orders, against the 20 needed.

**Would settle it.** One packet's rate, in ticks, derived with no number adjusted and compared with
measurement.

### D8. Light, and what it couples to *(derivation)*

**Question.** Light has polarization: an orientation across its direction of travel. The field has waves
that travel at the speed of light, but none drawn from it so far has a polarization, and the conserved
turning does not act as electric charge. Polarized light, and what it couples to, has to be drawn from the
one field without bringing in a second substance.

**In hand.** The available field strength is the pull-back of the area form on S². A single mode gives it
identically zero, so a one-particle photon is not obtained this way, and the waves that travel at light
speed (Goldstone modes) are scalar. The phase does not couple as a charge would. Over 4000 configurations
the energy is even in ∂α to 4.3 × 10⁻¹⁶, against 30.3 for a gauged control (`q1421_gauge.py`). The phase
sector orders as a superfluid, not a superconductor, and the Meissner effect is not yet derived.

**Tried (working notes).** A connection built out of the field carries nothing independently of the
field, no energy or momentum of its own; this is on record in five separate instances. So light cannot be
obtained by treating such a connection as a separate electromagnetic field.

**Would settle it.** A mode of the one field with two transverse polarizations at speed c, and a
conserved quantity it couples to. The coupling must be measured the way `q1421_gauge.py` measures it,
with a control that fires.

### D9. How packets sit on the ticks: the three numbers the sky tests rest on *(derivation)*

The thresholds in S1 and S2 are fixed only once three numbers are settled, and none is derived yet.

- **The coefficient tying the tick to gravity.** G = κ ℓ₀c⁴/E₀, with κ set to one. Every threshold moves
  by κ^{1/4}. For κ between 1/2π and 2π, the photon threshold lies between 0.9 and 2.2 × 10¹⁷ eV
  (`paper_numbers_2026_11_15.py`). Deriving gravity's strength (D4) would fix κ.
- **The time difference for fermions.** The field uses the symmetric three-point second difference, the
  stencil reflection positivity selects. If electrons and nucleons sit instead on a symmetric first-order
  difference, they carry four times the quartic coefficient. Light then never splits, so S2's prediction
  disappears, and every massive threshold falls by √2. Lattice field theory also knows that the plain
  symmetric first-order difference brings a spurious second branch (fermion doubling). Reflection
  positivity, the criterion that fixed the field's own stencil, has not yet been applied to fermions.
- **A composite packet's coefficient.** If a nucleon's quartic coefficient is suppressed by a factor
  s ≤ 1 relative to its constituents', its threshold rises by s^{−1/4}. That depends on what a nucleon is
  (D6).

All three sit on top of a further question, which bridge holds (D1, D2). Both are in play.

**Would settle it.** Each number derived. S1's comparison need not wait for them. It can be made now at
the stated values (κ = 1, the field's own stencil, s = 1), reporting how far each number would have to
move to change the verdict. No number may be moved after the comparison to rescue it.

### D10. Why the imprints in one present agree *(derivation)*

**Question.** Nothing in the turning points one way, and the past of any moment is the future of that
moment with its motion reversed. What remains is why the imprints held in any one present agree with one
another about which way is "before". Standard physics answers with a special distant past (the past
hypothesis); here the question has to be asked of the present.

**In hand.** For ten qubits under a real symmetric H, started from a product state, S(+t) = S(−t)
exactly, with S(0) the global minimum, and the spatializing map P₀ is odd in E (`q1708_illusion.py`). That
the past is the future of the motion-reversed present is a theorem of any law that runs equally well
backwards, not a finding of this framework.

**Would settle it.** Either the agreement follows from the turning, with records formed by the dynamics
agreeing in orientation without a special state, or it is stated as a condition on the present and
labelled *assumed*. As things stand, the past hypothesis has been relocated, not removed.

### D11. The flip as an expression of the clock *(derivation — smaller)*

**Question.** The essay uses the Dzhanibekov flip as an image. Could a packet lock its internal turning to
its spatial rotation, with three unequal moments of rotation? Only such a packet could show the flip in
space as an expression of its own clock.

**In hand.** `flip_at_zero.py`, which is textbook mechanics: a control, not evidence.

**Tried (working notes).** On the present form of the field the internal space is an exact product and
gives the clock no rigid-body expression. On the trace-penalising variant the vacuum is a flat disk
(moments 1 : 1 : 2), which wobbles and never flips. A flip needs a vacuum with three unequal axes.

**Would settle it.** A packet with locked rotation and three unequal moments, shown to flip.

---

## Answered — kept here so they are not reopened without new grounds

| question | answer | where |
|---|---|---|
| Does entanglement stop growing at a fixed ceiling? | **Refuted by measurement.** In a six-atom chain the entanglement of a part settles at a level that grows with the part's size (Kaufman et al., 2016). The easy escapes are declined. | essay, "Where the sky can say no" |
| Is there a special acceleration scale for galaxies? | **Withdrawn.** For L = f(X), X = \|∇θ\|², μ(X) = f′(X); a deep-MOND limit needs f ~ X^{3/2}, which no term here supplies. | appendix, "The setting" |
| Does ΔN·Δθ ≥ ½ hold for every state? | **No.** With a Holevo-type circular dispersion, 30 000 random states at each of d = 8, 16, 32 drive the product to zero. | `verify_companion_math.py` (claim 2) |
| Is the winding of the phase across space a charge? | **No.** Winding describes how the phase is arranged in space; the conserved quantity that behaves like charge is a rate. | appendix, "The count" |
| Is time itself a closed circle? | **No.** The circle belongs to the clock; time is the count of its turns. | essay, "Energy is a rate" |
| Is there a self-adjoint operator for "now"? | **No, by theorem.** [θ̂, N̂] = i cannot hold in any dimension (violation exactly 1); a covariant measure over the phase exists. | appendix; `povm_identity_check.py` |
| Do the Bell correlations test the framework? | **No.** Closing the phase around its cycle gives E(a, b) = cos(a − b) and S = 2√2. That reproduces quantum mechanics exactly, so it distinguishes nothing. | `chsh_closure.py` (Study I) |
| Can space's three dimensions be drawn from the syncing of clocks? (D3) | **Yes, tied to the selector A3** (closed by V. Luna, 25 November 2026). No positions are put in: separations come from how readily clocks fall into step. A still population's continuum has its vacuum's dimension; wander adds one direction for each inert combination. Both selectors cut the field's five-dimensional vacuum to three, and with each branch's own coupling both give three; with no selector it is five. The frame variant gives three at any wander; the present form when still, which a turned population reaches by settling. A3 itself is still an unearned input. | `d3_frames5.py` (route 33), `d3_frames6.py` (route 35), `d3_present.py` (route 36) |
| Is the rotation into imaginary time needed for unitarity? | **No.** The tick lattice is reflection positive, and that does the work directly. But the step it makes unitary is not the moving law's step (D2). | `q1415b_rp.py` |
