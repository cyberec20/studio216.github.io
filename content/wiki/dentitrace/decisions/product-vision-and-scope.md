# Product vision and scope

## D24 — Design analytics around the meaning and origin of data

**Design origin.** The August 14–15 structured reviews of audit and statistics explicitly evaluated real versus demonstration information, clinical activity versus financial collection, currency boundaries, and visual interpretation.

**Context.** A useful dashboard should not imply that fictional cases are genuine activity, that different currencies are additive, or that a treatment mentioned in two places is two treatments.

**Alternatives and decision.** The recorded Six Hats and Design Thinking reviews rejected silent fallback and mixed totals. They selected explicit real/demo origin, a visible demonstration fallback, separate currency interpretation, and visualizations organized around analytical questions. The financial design distinguished recorded collections from clinical activity and fiscal accounting.

**Rationale and trade-off.** An empty real-data view may be less visually impressive but is more trustworthy. A useful demonstration remains available without changing the meaning of the operational view. These decisions add constraints to filtering, export and presentation.

**Verification and outcome.** The September statistics and audit release introduced the visible surfaces; v1.0.3 aligns statistics PDF export with the resolved displayed query. The underlying review set also contains unverified broader regression obligations; the evidence does not certify every possible aggregate.

**Related reading.** [Financial statistics](../docs/clinical-finances.md#financial-statistics); [C07 — Structured thinking in product decision-making](../engineering/case-studies.md#c07-structured-thinking-in-product-decision-making).

## D01 — Reuse the platform; specialize the clinical engine

**Design origin.** The original product and reusable SaaS specifications chose an established platform foundation for a new dental domain. They set a professional release target with domain-specific clinical workflows.

**Context.** DentiTrace began with the opportunity to reuse platform capabilities and lessons from DiffDocs, an earlier Studios216 SaaS. The new product required a distinct dental business domain.

**Alternatives and decision.** The requirements explicitly selected reuse of an established SaaS foundation with a specialized dental engine. A completely fresh platform is a conceivable retrospective alternative, but no comparative historical evaluation of it has been established.

**Rationale.** The target was a professional release with traceability and modern interaction, not a bare minimum prototype. Reuse allowed engineering effort to focus on clinical information and workflows instead of reproducing all common platform responsibilities.

**Trade-off.** Inherited abstractions require review: reuse does not justify retaining unrelated business behavior. Clinical requirements and acceptance criteria must be specific to dentistry.

**Verification and outcome.** The current application is a distinct dental product with patient, encounter, dental chart, specialty, finance and scheduling workflows. The first public release is recorded on December 4, 2026. See [product overview](../docs/product-overview.md).

**Related reading.** [Product purpose](../docs/product-overview.md#purpose); [Released architecture](../docs/architecture.md#main-components).

## D02 — Define scope around the professional's work

**Design origin.** The initial product scope centered on recording dental findings, clinical documents, treatment estimates and internal receipts; inventory and country-specific fiscal accounting were explicitly outside that scope.

**Context.** The original vision emphasizes recording and reviewing findings quickly with a visual interface and usable clinical documents.

**Decision.** Distinguish clinical treatment estimates and internal receipts from country-specific fiscal invoicing. Inventory and country-specific tax accounting were explicitly outside the initial product scope. The selected product is a clinical workspace with financial tracking, rather than a general enterprise accounting suite.

**Rationale and trade-off.** The requirements establish the boundary directly. Reducing regulatory and administrative complexity is a retrospective interpretation of the boundary, not a recorded quantitative study. Clinics retain responsibility for their appropriate fiscal processes.

**Verification and outcome.** The current clinical finance workflow supports estimates, payments and internal receipts. The [official product FAQ](https://dentitrace.studios216.com/faq) describes that scope. Neither the requirement nor the release establishes implementation of every originally proposed capability.

**Related reading.** [Treatment estimates](../docs/clinical-finances.md#treatment-plans-and-estimates); [Clinical and subscription finances](../docs/clinical-finances.md#distinct-financial-contexts).

## D03 — Let the owner explore without entering real information

**Design origin.** The initial onboarding design called for removable fictional clinical cases, separated from actual patient information. Later clinical engine guidance preserved professional attribution in their historical records.

**Context.** An empty workspace requires users to create several related records before they can understand how a visit progresses.

**Decision.** Provide a prepared, removable fictional clinical dataset, separate from real clinic information. Later engine guidance explicitly preserves the historical professional attribution of demonstration records.

**Rationale.** Enable meaningful exploration of connected workflows without requiring genuine patient information for learning.

**Trade-off.** Demo data introduces lifecycle and separation responsibilities. Clearing it must distinguish fictional records from the clinic's own records.

**Verification and outcome.** The [official product FAQ](https://dentitrace.studios216.com/faq) and interface describe owner-controlled loading and preview-confirmed clearing. This supports the user workflow, not a measured onboarding conversion rate.

**Related reading.** [Explore with fictional cases](../docs/getting-started.md#explore-with-fictional-cases).

## D04 — Treat usability targets as design goals

**Design origin.** The initial product and interaction specifications set goals for efficient charting, fewer interactions, multilingual use and product adoption. Goals and measured results are distinct.

The original dental and UX requirements express aspirations for fast charting, fewer interactions and multilingual operation. They also define activation and retention targets. These were historical goals, not measured achievements.

The released English, Spanish and Portuguese experience and interactive chart are concrete outcomes. Numerical adoption, retention, universal click-count and recording-time targets are not claimed without appropriate measurement.

See [architecture and interaction](architecture-decisions.md).

**Related reading.** [Released functionality](../docs/product-overview.md#functional-scope); [D10 — One clinical canvas, reusable visual primitives](architecture-decisions.md#d10-one-clinical-canvas-reusable-visual-primitives); [C06 — Online navigation: diagnose, compare, improve, stop](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).
