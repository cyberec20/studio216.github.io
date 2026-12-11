# Calculation architecture decisions

## D03 — Separate shared state, module orchestration and mathematics

**Context.** The October 2025 refactor moved principal formulas into a calculation engine and introduced shared and module providers.

**Choice.** Instead of duplicated screen-local state, the architecture uses a shared store and module-specific orchestration.

**Trade-off and outcome.** Modules need explicit dependencies and state transitions. The source corroborates the main components, not universal compliance with every historical architecture rule.

## D04 — Use calculation anchors rather than an unrestricted circular solver

**Context.** Voltage, current, P, Q, S and power factor cannot all be independently edited while preserving their relationships.

**Choice.** Interaction rules define the retained quantity based on the edit. Voltage changes preserve apparent power and derive current; reactive-power changes derive active power and power factor from apparent power.

**Trade-off and outcome.** Anchors make interaction explainable but require deliberate handling of efficiency and navigation. The provider and engine implement explicit targets. See [C02 — Designing bidirectional power calculations](../engineering/case-studies.md#c02-designing-bidirectional-power-calculations).

## D05 — Preserve exact shared values across module transitions

**Context.** The November 21, 2025 changelog records apparent-power drift when voltage changed in Short Circuit.

**Choice.** Preserve the original apparent-power anchor rather than reconstruct it from rounded display values; reset residual efficiency on relevant satellite-module electrical edits.

**Trade-off and outcome.** The current code contains these paths, but the historical correction has not been independently repeated on a device. See [C03 — Preserving electrical context across modules](../engineering/case-studies.md#c03-preserving-electrical-context-across-modules).
