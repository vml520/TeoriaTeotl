# Heat — does a concentration of turning hold its region cold and push heat outward?

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **NOT GENERAL.** The concentration is always cold (H1 holds in 12 of 12 settings).
> - **Weak hold:** near clocks heat up too (H2 fails).
> - **Strong hold:** far clocks cool too (H3 fails).
> - All three hold only at J = 0.025, M = 40, where near clocks are at × 0.25 and far clocks at × 6.4.
> - *Post hoc reading, not registered:* heat sits wherever clocks slip against the concentration. The boundary
>   of what it holds moves outward as the hold strengthens.
> - **Where the heat sits.** In the clearest case it rises to the farthest clocks. Some settings at J = 0.04
>   read "edge-peaked", but only in a profile where every tenth is cooler than the control.
> - Outputs: `../code/d4_contraction_heat_{015,025,04,10,summary}_out.txt`.

*Registered 28 November 2026, before the script was written. Requested by V. Luna: "Can we also track
temperature of each system? … This is not an EM study, only a heat study." Drafted by Claude (Claude Code). It
runs on the same runs as D4 route 4 ([`D4_route4_prereg.md`](D4_route4_prereg.md)). It reads heat only: no
interpretation in terms of electromagnetism is made.*

## Why

Route 2b's readout, partly locked: clocks in and near the concentration were cold, held in step. Clocks far
out were hot, slipping, and hotter than with no concentration at all. Is that general, and where is the heat:
at the edge of what the concentration holds, or simply far away?

## The arena and the settings

D4 route 4's arena and population, with arm A only (a concentration at s_c = 0 with no precession). The
settings are every pairing of:
- **J = 0.015, 0.025, 0.04 and 0.10;**
- **M = 20, 40 and 80.**

Each J has one control without the concentration. Burn-in and run as in route 4.

## Heat

- **Slow heat T_slow:** the variance of a clock's 100-tick window means of its per-tick phase advance. This is
  the heat of beats and slips, with the jitter filtered out.
- **Kinetic temperature T:** the per-tick variance. It is reported, but decides nothing.
- **Grouping:** by the natural-rate distance rᵢ of route 4, which is fixed before the run. The near and far
  quarters are compared with **the same clocks** in the control.

## Statements tested, per setting

- **H1 — cold inside:** the concentration's T_slow is below the control population's mean T_slow.
- **H2 — cold near:** the near quarter's T_slow is below the same clocks' T_slow in the control.
- **H3 — hot outside:** the far quarter's T_slow is above the same clocks' T_slow in the control.
- **Where the heat sits.** Take T_slow (with the concentration) / T_slow (control) for each tenth of the
  population by rᵢ.
  - **EDGE-PEAKED** if the hottest tenth is not the farthest, and is at least 1.5 × the farthest.
  - **HOT FAR** otherwise.

## Verdict

- A setting is **partly locked** if its control's mean overlap is below 0.9.
- **GENERAL** if H1, H2 and H3 all hold in every partly locked setting.
- **NOT GENERAL** otherwise, listing the settings and statements that fail.
- Fully locked settings are reported, but are not part of the verdict. The expectation there is cold and even.
- **Where the heat sits** is reported for every partly locked setting.
- **Expectation:** H1 and H2 everywhere, and H3 where the concentration locks some but not all of the
  clocks. Where the heat sits is unknown.
