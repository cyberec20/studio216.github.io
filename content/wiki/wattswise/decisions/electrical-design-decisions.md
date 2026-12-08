# Electrical model and interaction decisions

## D08 — Separate simple current deviation from phasor analysis

**Context and choice.** The imbalance plan distinguished arithmetic diagnosis from vector analysis. The engine implements both, with the advanced mode gated.

**Trade-off and outcome.** Magnitudes alone do not establish negative-sequence current. The advanced calculation requires meaningful phasors and a valid positive-sequence denominator. See [three-phase imbalance](../docs/three-phase-imbalance.md).

## D07 — Distinguish nominal references from conductor properties

**Context and choice.** A user may need a conductor reference without a full sizing study. The implementation uses an identifier and curated table with separate nominal labels, actual area, R and X rather than the originally proposed continuous conversion model.

**Trade-off and outcome.** A finite table supports reuse but cannot represent every conductor. See [conductors](../docs/conductors.md).

## D06 — Treat regional settings as editable context

**Context and choice.** The master plan proposed universal formulas and regional suggestions rather than one imposed code. Presets and manual overrides implement this intent.

**Trade-off and outcome.** Faster setup does not establish regulatory conformity. See [presets and units](../docs/presets-and-units.md).
