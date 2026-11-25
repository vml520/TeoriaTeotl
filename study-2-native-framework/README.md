# Study II — the native framework

*In progress. This folder is set up; its contents are added as each piece is settled.*

Study II builds Teotl Field Theory from its own primitives and asks what follows from them. It does not
start from another theory and modify it, and it does not count agreement with another theory as
success. Its only external judge is measurement. (For how this differs from the project's first study,
see the [root README](../README.md).)

## The primitives — stated, not derived

- **Time is the count of a field's turning.** There is no external clock. The field has, at every
  point, a phase that turns; how much it has turned is how much time has passed.
- **Time ticks.** The count advances in discrete steps of τ₀ ≈ 1.35 × 10⁻⁴³ s; space is continuous.
  The size of the tick is read from the strength of gravity, not derived.
- **One field.** It takes values in the 2 × 2 complex matrices. Its form — in particular the term that
  shapes its lowest-energy states — is a stated choice, open to revision.

## What follows from them — each checked

- **Energy is the rate of turning**, and the tick gives it a ceiling: half a turn per tick.
- **Mass is a rate of cycling.** A direction in which the field has a restoring force cycles at a rate
  that is its mass; a direction without one does not cycle at all.
- **There is one present.** The ticks define simultaneity everywhere at once; exact Lorentz
  invariance is an extraordinarily good approximation, not a law.
- **Probabilities add up** because each tick connects to the next with reflection positivity; no
  rotation into imaginary time is assumed.

## How it reads gravity and matter — open work

- **Gravity is a rate:** the rate of dilation and contraction toward a concentration of turning. The
  contraction is an inward flow on flat space, not a shrinking of lengths or a curved geometry. The
  flow's shape is still taken from observation rather than drawn from the turning.
- **Matter is persistent packets of turning, with no intrinsic properties.** What makes a packet
  last, and which kinds can, is not yet settled.

## How the work is done

- **Native terms.** Quantities are stated in the framework's own units and invariants — the tick,
  counts of turns — not borrowed from another theory.
- **Other theories are not targets.** Agreement with them is a consistency check; disagreement is
  where the predictions are.
- **Measurement is the only external judge**, and nothing is tuned to fit it.
- **Pre-registration.** Every computation states in advance what would count as passing or failing,
  and failures are reported as plainly as successes.
- **Unsolved, not absent.** What the framework has not yet derived — light, the quantum rules, the
  rates at which packets of matter turn — is listed as open work, never as missing from nature.
- **Nothing is inherited from Study I** without being re-derived here first.
- **One test at a time.** Each open question is taken by one route with one pre-registration. If the
  test fails, the failure is recorded and a different path is taken; a question is not split into
  sub-questions.

## Contents

- [*A discrete-time field: what it supplies, and what it does not*](DISCRETE_TIME_FIELD.md) — the
  mathematical companion to the essay *Teotl and Ticking Time*: time as a count, the tick and its energy
  ceiling, mass as a rate, one present, why probabilities add up, what is still open, and where the sky
  can say no. Its appendix states each result compactly, with the numbers obtained.

- [`code/`](code/) — the scripts behind the essay's numbers, with a table matching each number to its
  script; [`preregs/`](preregs/) — what each computation predicted before it ran.

- [Open questions](OPEN_QUESTIONS.md) — the work the framework still owes, stated in its own terms:
  three the sky can answer and eleven derivations, most fundamental first, with what each would take to
  settle. The first derivation's pre-registration is [`preregs/D1_prereg.md`](preregs/D1_prereg.md).

## Planned contents

- The axioms, each labelled as assumed, derived, or matched to observation.
