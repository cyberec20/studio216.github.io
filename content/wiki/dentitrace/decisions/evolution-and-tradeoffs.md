# Evolution and trade-offs

The original requirements are a record of intention, not a description of the final release. The development history contains explicit changes of scope, refinements and decisions to preserve existing behavior.

## D17 — Reconcile before planning new work

**Design origin.** In August 2026, inspection of the existing UI and accessibility implementation revealed that planned tasks were already present. The owner redirected the plan toward the remaining work.

In August 2026, the owner redirected the UI and accessibility work after inspection showed that several proposed tasks were already implemented. The plan was reduced to work that remained necessary. Evidence with uncertain attribution had to be reconciled before implementation or closure.

The decision is significant because the planning artifact was not treated as more authoritative than the actual repository. Rewriting a plan to reflect reality is different from rewriting acceptance criteria to make an incomplete implementation appear complete.

**Related reading.** [Proportional implementation control](../engineering/implementation-governance.md#proportional-control).

## D19 — Balance efficiency with clinical correctness

**Design origin.** After the December 4, 2026 launch, online-navigation comparisons showed opportunities to reduce repeated work. The final investigation retained requests whose removal could compromise freshness.

The December online optimization started from observed navigation friction. The cumulative work separated independent reads, preserved the patient workspace and reduced repeated dental graphics requests. Later investigations retained certain fresh reads rather than remove them without a sufficient validity contract.

This is an example of an evidence-based stopping decision. The last release improvement had a measurable request-count benefit, but no sustained additional latency improvement was established. The outcome is architectural efficiency, not another claimed acceleration.

**Related reading.** [D13 — Maintain freshness rather than maximizing cache hits](architecture-decisions.md#d13-maintain-freshness-rather-than-maximizing-cache-hits); [C06 — Online navigation: diagnose, compare, improve, stop](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D18 — Expand selectively, not mechanically

**Design origin.** Specialty forms and coded diagnoses were initially later-phase goals. Subsequent clinical design work selected and refined the capabilities included in the released workspace.

The early dental requirements placed specialty documentation and coded diagnoses in later phases. They became part of the released workspace. Their design was refined through explicit decisions about fields, historical context and rendering, not by simply activating every proposed item.

The original product documents also contain ambitions and scope exclusions. Only the released capabilities are described in the [functional wiki](../index.md). Historical exclusions are useful here when they explain a substantive product choice, not as an inventory of unfinished work.

**Related reading.** [Released clinical forms](../docs/clinical-care.md#clinical-forms); [Diagnostic catalogs](../docs/clinical-care.md#catalogs); [D08 — Capture professional judgment without inventing clinical rules](clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules).

## Timeline of selected decisions

| Period | Documented evolution |
| --- | --- |
| March 2026 | Reuse the SaaS foundation; define the dental domain, interactive chart and QA principles |
| July–August 2026 | Refine clinic configuration, catalog customization, clinical permissions and session collaboration |
| October 2026 | Expand specialty forms, preserve historical notation and consent context, correct out-of-scope changes |
| November 2026 | Refine prosthesis representation, parallel clinical work, provider-independent commercial behavior and document processing |
| December 2026 | Release publicly, compare online behavior, consolidate v1.0.3 |

The sequence above describes recorded milestones, not an assertion that every proposed requirement was delivered on its original schedule. See [engineering governance](../engineering/implementation-governance.md) and [case studies](../engineering/case-studies.md).
