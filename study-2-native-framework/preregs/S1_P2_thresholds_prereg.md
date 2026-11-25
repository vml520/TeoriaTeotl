# S1 under bridge P2 — the thresholds

> **BANNER (2026-11-22, added after the run; the registration below is unchanged):**
> - **Run: both controls pass, and every registered prediction holds.**
> - C1 reproduces Saveliev et al.'s bounds at 0.97 (⁴He), 0.93 (¹⁶O) and 0.87 (⁵⁶Fe) of the published values.
>   Its unregistered 10^19.6 eV column also agrees (0.90–1.06), so that summary now checks out.
> - C2 matches to 3.5 × 10⁻¹⁶.
> - Ceilings: ⁴He 1.07 × 10¹⁹, ¹⁶O 2.44 × 10¹⁹, ⁵⁶Fe 4.72 × 10¹⁹ eV.
> - Protons: the smallest photon that can make a pion has 0.030 eV (126 kT), at E = 3.2 × 10¹⁸ eV.
> - Found in the run: the emitted nucleon carries about 60–66% of the nucleus's momentum at threshold. So
>   the ceiling is set by the nucleus's mass, not its separation energy.
> - Output: [`../code/s1_p2_thresholds_out.txt`](../code/s1_p2_thresholds_out.txt).

*Registered 22 November 2026, before the script was written. Study II, sky question S1 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md), for the bridge P2 of D1. Drafted by Claude (Claude Code) for V. Luna.*

## What is computed

Under bridge P2 every particle's leading correction is negative and universal:
E² = p² + m² − a p⁴, with a = π²/(3E₀²), the same size as P2′'s and opposite in sign. In the papers' notation
this is η = −π/6 with the non-reduced Planck mass, since E₀/M_Pl = √(2π). A nucleus of A nucleons carries
a/A², the same prescription used for S1 under P2′ and by Saveliev, Maccione and Sigl (arXiv:1101.2903).

This is a computation of predictions, not yet a test. The test is S1's comparison with composition data,
which is pre-registered separately.

**N — nuclei (the P2 ceiling).** Under a negative coefficient a nucleus can shed a nucleon on its own above
some energy. Momentum is split between the fragment, x for the emitted nucleon and 1 − x for the A − 1
fragment, with everything collinear. Break-up opens when

  M_{A−1}²/(1 − x) + m_N²/x − M_A²  ≤  a p⁴ [x³ + (1 − x)³/(A − 1)² − 1/A²]

for some x. The condition is linear in a p⁴, so the threshold is one minimisation over x per nucleus and
channel (neutron or proton emission). The lower of the two channels is the nucleus's ceiling. The ceiling
scales exactly as a^(−1/4).

**P — protons.** A proton does not break up. Its exposure is photopion production on the cosmic microwave
background, p + γ → p + π⁰, the process behind the GZK cut. The pion carries the same coefficient (s = 1).
For a head-on photon of energy ε, with the pion taking a fraction y of the momentum, the reaction opens when

  4εE ≥ min over y of [ μ_p′²/(1 − y) + μ_π²/y − μ_p² ],  with μ_i² = m_i² − a p_i⁴.

**Inputs, stated.**
- Masses: m_p = 938.272, m_n = 939.565, m_π⁰ = 134.977 MeV. M_A = A × 931.494 MeV, good to about 0.1%,
  which moves a threshold by at most 0.03%. M_{A−1} = M_A − m_N + S_N.
- Separation energies S_n and S_p (MeV), typed from standard nuclear mass tables (AME):

  | nucleus | ⁴He | ¹²C | ¹⁴N | ¹⁶O | ²⁸Si | ⁵⁶Fe |
  |---|---|---|---|---|---|---|
  | S_n | 20.578 | 18.722 | 10.553 | 15.664 | 17.180 | 11.197 |
  | S_p | 19.814 | 15.957 | 7.551 | 12.128 | 11.585 | 10.183 |

  A threshold scales as S^(1/4), so an error of 1% in S moves it by 0.25%.
- E₀ = h/τ₀ with τ₀ = 1.351385 × 10⁻⁴³ s. The cosmic microwave background is at T = 2.7255 K.
- **Imported assumption, labelled:** once break-up is open it is fast compared with the travel time, as
  Saveliev et al. assume. The rate is not computed here.

## Controls (fixed before the run)

- **C1.** The same code, run at the papers' η and M_Pl, must reproduce Saveliev et al.'s negative-sign
  bounds for a nucleus present at 10²⁰ eV to within a factor of 1.5. The abstract gives them, verbatim, as
  ⁴He −7 × 10⁻⁵, ¹⁶O −2 × 10⁻³ and ⁵⁶Fe −3 × 10⁻². The 10^19.6 eV column has been read only in summary
  (⁴He −3 × 10⁻³, ¹⁶O −7 × 10⁻², ⁵⁶Fe −1), so it is printed for comparison but is not a gate.
- **C2.** At a = 0 the photopion threshold must reproduce εE = [(m_p + m_π)² − m_p²]/4 = 6.79 × 10¹⁶ eV² to
  a relative error of 10⁻⁶.
- **If either control fails, the code is wrong; stop.**

## Predictions, registered now

These come from scaling the published bounds by a^(−1/4).

- **N.** P2's ceilings are about 1.1 × 10¹⁹ eV for ⁴He, 2.5 × 10¹⁹ eV for ¹⁶O and 4.9 × 10¹⁹ eV for ⁵⁶Fe.
  Every nucleus up to iron breaks up below 10²⁰ eV. P2′'s ceilings are 1.2 × 10¹⁹, 4.8 × 10¹⁹ and
  1.7 × 10²⁰ eV, so the two bridges are close for light nuclei and differ by about 3.5 times for iron.
- **P.** At large E the a p⁴ term dominates, and the threshold photon energy grows as E³. Its smallest
  value, at any proton energy, is about 0.03 eV, near E ≈ 3 × 10¹⁸ eV. That is about 130 kT of the
  background, so **under P2, photopion production on the microwave background never opens, and there is
  no GZK cut for protons.**

## Printed, not gated

- Sensitivities, from D9. An order-one coefficient κ in G moves every ceiling by κ^(1/4). The fermion
  first-order stencil multiplies a by 4, so ceilings fall by √2. A compositeness factor s raises them by
  s^(−1/4).
- S1's ceiling table under both bridges, side by side.

## What this cannot decide

- Whether the observed suppression of the flux above ~4 × 10¹⁹ eV is a GZK cut or the sources running
  out. Auger's own fits favour the second, with mixed composition.
- Break-up through other channels, such as emitting an alpha particle, which could only lower P2's
  ceilings.
- Photodisintegration on background light under P2. Saveliev et al. did not bound it either.
- The rate of break-up above threshold.
