# S1 — the comparison with composition data, for both bridges

> **BANNER (2026-11-22, added after the run; the registration and amendments below are unchanged):**
> - **P2 is REFUTED at the stated values** (κ = 1, s = 1, three-point stencil). In the top three bins
>   (10^19.74, 10^19.85, 10^20.0 eV; 193 events) only protons can arrive under P2, but ⟨ln A⟩ is 1.8–3.2
>   under every model. The violation is 4.6–5.1σ (EPOS-LHC), 3.3–3.7σ (QGSJetII-04) and 5.3–5.5σ
>   (Sibyll 2.3d, read off the figure).
> - Allowing nuclei heavier than iron does not rescue it.
> - The escape would need κ ≥ 11 (ceilings × 1.83, outside the stated 1/2π to 2π), or s ≲ 1/11, or break-up
>   slower than the imported assumption.
> - **P2′ survives**, which confirms nothing. Its largest strain is 3.4σ under QGSJetII-04, a model the data
>   disfavours.
> - Control C3 passes: the conversion reproduces Fig. 16 within 0.11.
> - Output: [`../code/s1_comparison_out.txt`](../code/s1_comparison_out.txt). The Telescope Array secondary
>   was not obtained.

*Registered 22 November 2026, before any bin of the data below was examined against the ceilings. Study II,
sky question S1 in [`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna.*

**Disclosure.** The registrant knows the published trends in general terms: the Pierre Auger Observatory
finds the mix growing heavier with energy, and the Telescope Array reads its few highest-energy events as
light. No bin value has been set against these ceilings before this registration.

## What is tested

At each energy E, each bridge allows only certain mass numbers A to arrive intact. Nuclei heavier than iron
are rare in cosmic rays and are taken as absent; if they were present, both bridges' conditions would
loosen.

- **P2′:** A ≥ A_min(E) = E/(3.02 × 10¹⁸ eV). Lighter nuclei radiate (vacuum Cherenkov).
- **P2:** A = 1 always, or any A whose break-up ceiling exceeds E. The ceilings are from
  `s1_p2_thresholds.py`, evaluated for every A from 4 to 56, using a generic separation energy of 8 MeV
  between the six computed nuclei; the ceiling is set by the mass, not the separation energy. Above iron's
  ceiling (4.72 × 10¹⁹ eV) only protons arrive.

κ = 1, s = 1, and the field's three-point stencil are held at their stated values. After the verdict, the
script reports how far κ would have to move to remove each violation. No number is moved to rescue a bridge.

## The conditions

These are exact for any mixture on the allowed set, using the first two moments of ln A.

- **P2′** (support [ln A_min, ln 56]):
  - (a) ⟨ln A⟩ ≥ ln A_min;
  - (b) σ²(ln A) ≤ (ln 56 − ⟨ln A⟩)(⟨ln A⟩ − ln A_min).
- **P2** (support {0} ∪ [ln A_L, ln 56], where A_L(E) is the lightest nucleus still intact at E):
  - (c) σ²(ln A) ≤ ⟨ln A⟩(ln 56 − ⟨ln A⟩);
  - (d) if ⟨ln A⟩ < ln A_L, then σ²(ln A) ≥ ⟨ln A⟩(ln A_L − ⟨ln A⟩). A mean that falls in the gap needs
    protons and heavy nuclei together, and so a wide spread;
  - (e) above 4.72 × 10¹⁹ eV, ⟨ln A⟩ = 0.

## The data (chosen by rule, before looking)

- **Primary.** The Pierre Auger Observatory's most recent publication that gives ⟨ln A⟩ and σ²(ln A) per
  energy bin, for each hadronic interaction model it uses, reaching the highest energies. If it gives only
  ⟨X_max⟩ and σ(X_max), the conversion that publication states is used. Statistical and systematic
  uncertainties are taken as published and combined in quadrature.
- **Energy scale.** Each bin is evaluated at its stated energy lowered by the publication's energy-scale
  systematic (expected about 14%). That is the choice most favourable to both bridges, since lower energies
  loosen every ceiling.
- **Secondary, printed and not gated.** The Telescope Array's published composition at the top. Auger's
  four-group fraction fits are also printed, if obtained; they replace the fraction rule proposed in S1
  because four groups cannot represent A_min(E) continuously.

## Verdict rule

- **Violation.** A condition is violated in a bin, under one model, if the measured value lies beyond its
  bound by more than 3σ (statistical and systematic combined).
- **Refutation.** A bridge is **refuted** if some bin above 3 × 10¹⁸ eV violates one of its conditions
  under **every** model the publication gives. Otherwise it survives this test, which confirms nothing.
- **If both bridges are refuted,** route 1's bridges fail S1 as stated. That is recorded, and a different
  path is taken (Vic's rule). The published essay changes only on a refutation, and only as V. Luna decides.

## What this cannot decide

- Converting X_max to ln A depends on the hadronic interaction model. Requiring every model guards against
  this, but does not remove it.
- The imported assumption that radiation (P2′) and break-up (P2) are fast once they open.
- Whether the flux suppression above ~4 × 10¹⁹ eV is a propagation effect or the sources running out.

## Amendment 1 (22 November 2026, before any bin was converted or compared)

- **The primary publication and what it gives.** The rule selects Auger, *Phys. Rev. D* 111, 022003 (2025),
  arXiv:2406.06319: surface-detector X_max from deep learning, 10^18.5 to above 10^19.9 eV. It gives
  ⟨X_max⟩ and σ(X_max) per bin in its Table 4, with statistical and asymmetric systematic uncertainties. It
  gives ⟨ln A⟩ and σ²(ln A) only in a figure (Fig. 16), and **states no conversion.**
- **The substitute, declared now.** The collaboration's standard parametrization (Abreu et al., JCAP 2013)
  converts each bin, with the published parameters for the same three models the paper shows: EPOS-LHC,
  Sibyll 2.3d and QGSJetII-04. The source of the parameters is recorded with the result and cross-checked
  where a second source exists.
- **Asymmetric systematics.** For each condition, the side of the systematic that moves the value toward
  the bound is used, combined in quadrature with the statistical error. That is the choice most favourable
  to the bridge.
- **Table 4 is verified against the paper's PDF text before use.**

## Amendment 2 (22 November 2026, before any condition was computed)

- **Table 4 verified.** Every row was read directly from the typeset appendix (PDF p. 27) and matches.
  The top-bin event counts (Table 5) are 277, 113, 54 and 26.
- **Parameters found.**
  - EPOS-LHC and QGSJetII-04: the astrotools implementation of the Abreu et al. parametrization. Its
    comments attribute the values to the Auger ICRC 2015 data file (set "[4]", used) and to GAP-2014-083
    (set "[5]", printed as a parameter-sensitivity check). Not verified against those primary documents.
  - **Sibyll 2.3d: no parameters found in any source read.**
- **Disclosure.** Fig. 16 of the publication, its own ⟨ln A⟩ and σ²(ln A) for all three models, was
  viewed while locating it, before this amendment. No condition had been computed.
- **Control C3 (new).** The EPOS-LHC and QGSJetII-04 moments converted here must agree with Fig. 16 within
  0.25 in ⟨ln A⟩. My readings of Fig. 16 (DNN points, approximate), recorded before converting:

  | E (EeV) | 3.5 | 14 | 28 | 44 | 55 | 100 |
  |---|---|---|---|---|---|---|
  | EPOS-LHC | 1.0 | 1.8 | 2.45 | 2.6 | 2.55 | 2.95 |
  | QGSJetII-04 | 0.4 | 1.15 | 1.65 | 1.85 | 1.8 | 2.1 |

  σ²(ln A) for QGSJetII-04 is about −1.2 throughout.
- **Sibyll 2.3d.** Its moments are read off Fig. 16, with a reading uncertainty of ±0.15 (⟨ln A⟩) and ±0.25
  (σ²). Its systematic is taken equal to EPOS-LHC's converted systematic, an approximation stated as such.

  | E (EeV) | 3.5 | 5.6 | 8.9 | 14 | 22 | 28 | 35 | 44 | 55 | 71 | 100 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | ⟨ln A⟩ | 1.3 | 1.7 | 1.9 | 2.15 | 2.6 | 2.75 | 2.85 | 2.9 | 2.85 | 2.9 | 3.2 |
  | σ²(ln A) | 0.2 | 0.1 | 0.0 | −0.1 | −0.1 | −0.1 | −0.15 | −0.2 | −0.3 | −0.25 | −0.2 |

- **Energy.** The conversion uses each bin's stated energy, and the ceilings use that energy lowered by
  14%. A check, converting at the lowered energy as well, is printed and not gated.
- The rule, the conditions and the 3σ threshold are unchanged.
