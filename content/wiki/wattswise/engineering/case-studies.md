# Case studies — electrical engineering under human direction

The cases are ordered by professional materiality, not by identifier or date. Each describes a concrete engineering problem, the decision taken and the available evidence. Historical reported outcomes are distinguished from verified observations.

## C03 — Preserving electrical context across modules

**Problem.** The November 21, 2025 changelog reports apparent-power drift after changing voltage in Short Circuit and residual mechanical efficiency affecting electrical context.

**Decision.** Preserve the apparent-power anchor and reset efficiency for relevant satellite-module electrical edits.

**Evidence.** The short-circuit, voltage-drop and power-factor providers contain these paths. A new isolated test confirmed that the original calculation engine retains an exact apparent-power input while deriving current. That focused test does not establish the complete screen-to-screen interaction or efficiency reset on a device.

**Lesson.** Shared state needs rules about precision and physical meaning. For example, the isolated engine check retained 123.456789 kVA exactly while deriving current at a new voltage. This establishes the engine relationship, not the complete navigation flow. See [D05 — Preserve exact shared values across module transitions](../decisions/calculation-architecture.md#d05-preserve-exact-shared-values-across-module-transitions).

## C02 — Designing bidirectional power calculations

**Problem.** Power, current and power factor are interdependent.

**Decision.** October 2025 records and project rules define retained anchors and explicit calculation targets. Historical revisions addressed editing behavior and empty input versus numerical zero.

**Evidence and outcome.** The provider dispatches explicit targets after a debounce. The current parser uses a zero fallback, so the historic empty-field design is not a universal current guarantee.

**Lesson.** The meaning of an edit is part of a reactive calculation model. In a balanced three-phase circuit at unity efficiency, 400 V line-to-line, 10 A and a power factor of 0.8 yield approximately 6.93 kVA, 5.54 kW and 4.16 kVAR. An edit to voltage instead preserves apparent power and solves current. See the [power and current calculation model](../docs/power-and-current.md#model-and-illustrative-example) and [D04 — Use calculation anchors rather than an unrestricted circular solver](../decisions/calculation-architecture.md#d04-use-calculation-anchors-rather-than-an-unrestricted-circular-solver).

## C04 — Scope discipline in an engineering product

**Problem.** The master plan contemplated a larger suite including motor and other calculations.

**Decision.** The addendum postpones comprehensive conductor sizing and prioritizes a reference tool. The historical case account records broader prioritization of core tools.

**Outcome.** The reference home contains nine calculation screens. Proposed broader functions are not advertised as delivered. See [D02 — Prioritize recurring calculations over comprehensive design automation](../decisions/product-vision-and-scope.md#d02-prioritize-recurring-calculations-over-comprehensive-design-automation).

**Lesson.** Scope reduction can preserve a coherent product.

## C05 — The 216-hour development milestone

**Context.** November 20–21, 2025 case documents record 216 hours of active work.

**Human-led work.** The documented process includes defining engineering rules, refining scope and choosing architecture with AI-assisted implementation.

**Evidence boundary.** The public article defines the milestone as first submission to Google Play for review. Conventional effort, avoided cost and asset valuation figures in the original studies were estimates, not measured counterfactuals.

**Lesson.** A milestone illustrates a process without becoming a universal productivity benchmark. See the [public account](https://studios216.com/articles/en/from-spreadsheets-to-wattswise-in-216-hours/).

## C01 — From spreadsheets to connected calculation

**Problem.** Repeated calculations required finding the correct spreadsheet and transferring values.

**Decision.** The domain owner framed the product around reduced re-entry rather than replacing every spreadsheet. The plan called for persistent and interconnected calculations.

**Evidence and outcome.** The reference home exposes nine tools and related providers share electrical context. No measured task-time saving is established.

**Lesson.** A calculator can solve the right equation and still impose workflow friction. See [D01 — Replace repeated data transfer with a connected calculation context](../decisions/product-vision-and-scope.md#d01-replace-repeated-data-transfer-with-a-connected-calculation-context).

## C06 — From a local calculator to a maintained commercial application

**Problem.** A calculation engine does not itself provide persistence, conditional access or ongoing platform compatibility.

**Decisions.** Module plans and release records describe local state, project files and access. July 2026 notes record Android billing and SDK modernization.

**Evidence and outcome.** The source and archive contain these capabilities; commercial fulfillment and store rollout remain external verification questions.

**Lesson.** Product readiness extends beyond mathematical correctness. See [D09 — Retain local context and make project exchange explicit](../decisions/commercial-design-decisions.md#d09-retain-local-context-and-make-project-exchange-explicit) and [D11 — Preserve the engineering model while modernizing dependencies](../decisions/evolution-and-tradeoffs.md#d11-preserve-the-engineering-model-while-modernizing-dependencies).

## Find cases by the question they answer

C01 explains the move from spreadsheets to a connected workflow; C02 explains bidirectional calculation; C03 explains preservation of shared electrical context; C05 describes the historical 216-hour milestone. Consult [verification and regression](verification-and-regression.md) for the limits of the recorded checks.
