# Product vision and scope decisions

## D01 — Replace repeated data transfer with a connected calculation context

**Context.** Repeated electrical work involved finding spreadsheets, checking assumptions and transferring values between tools.

**Alternatives and choice.** Instead of independent formula screens, the October 2025 plan chose interconnected calculations with persistent context to reduce repeated entry.

**Trade-off and outcome.** Shared state reduces duplication but introduces consistency obligations. The reconciled implementation contains shared state and module providers; no measured task-time reduction is inferred. See [architecture](../docs/architecture.md) and [C01 — From spreadsheets to connected calculation](../engineering/case-studies.md#c01-from-spreadsheets-to-connected-calculation).

## D02 — Prioritize recurring calculations over comprehensive design automation

**Context.** The master plan listed motor, lighting and demand calculations alongside core tools.

**Choice.** The addendum explicitly postponed comprehensive conductor sizing in favor of an AWG/metric reference. The historical case account also describes prioritization of core tools over broader scope.

**Trade-off and outcome.** Nine calculation destinations cover a bounded set of tasks. The source corroborates the implemented scope, not every historical reason for postponement. See [product overview](../docs/product-overview.md).
