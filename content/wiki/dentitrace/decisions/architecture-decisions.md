# Architecture and interaction decisions

## D21 — Separate clinic context from professional and administrative authority

**Design origin.** The March requirements placed clinic membership at the center of authorization; the June 18 administrative and clinical authority plan and August session design refined the distinction between the clinic owner, permanent team and invited participant.

**Context.** A person can belong to several clinics, and managing a clinic is not the same activity as treating a patient. A temporary invitation is not equivalent to permanent membership.

**Alternatives and decision.** The recorded design replaced broad session delegation with encounter-specific collaboration and retained independent administrative and clinical responsibilities. A clinic switch changes the workspace, not the identity of the user.

**Rationale and trade-off.** Keep the clinic, professional responsibility and authorized task as separate concepts. This makes role changes and context changes explicit rather than treating the owner role as unlimited authority. The cost is a more demanding authorization and interaction model.

**Verification and outcome.** The November release added invitation lifecycle and revocation safeguards; v0.72 corrected clinic selection after revocation, and v1.0.3 preserves context-aware reads. These are released behaviors with selected regression evidence, not a proof of all possible permission combinations.

**Related reading.** [Membership and delegation](../docs/collaboration.md#membership-and-delegation); [Clinic context and permissions](../docs/trust-and-responsibilities.md#clinic-context-and-permissions); [C02 — Clinical collaboration: divide tasks without conflating responsibility](../engineering/case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility).

## D23 — Keep clinical changes and their audit evidence consistent

**Design origin.** In October 2026, the cancellation and deletion design required a human reason for selected manual clinical actions, preserved existing historical records and adopted a single transaction for the covered change and its audit entry. On October 29 the owner explicitly narrowed the scope.

**Context.** A cancellation is both a change to care-related information and an accountable event. Recording only one of those two facts can misrepresent what occurred.

**Alternatives and decision.** The owner retained the covered manual clinical operations, relevant audit projection and regression obligations rather than expanding the work into unrelated administrative or external-provider operations. The selected transactional approach binds the covered change to its audit evidence.

**Rationale and trade-off.** Consistency matters more than an apparently comprehensive refactor. This requires deliberate failure-path and concurrent-operation checks; it does not imply that every event in the entire application has the same transaction semantics.

**Verification and outcome.** October evidence records 25 passing isolated PostgreSQL checks, six Chromium scenarios and a later 652-test Python regression run with no failures. The database checks include selected rollback and concurrent appointment cancellation scenarios; not every clinical family was exercised through a complete HTTP environment.

**Related reading.** [Traceability and historical information](../docs/trust-and-responsibilities.md#traceability-and-historical-information); [C09 — Transactional integrity and controlled audit scope](../engineering/case-studies.md#c09-transactional-integrity-and-controlled-audit-scope).

## D12 — Separate document processing from ordinary clinical interaction

**Design origin.** On November 27, 2026, document-processing experiments evaluated rendering parallelism against ordinary application responsiveness, with bounded processing selected after measuring the trade-off.

**Context.** A clinic should be able to continue ordinary interaction while potentially heavier document work is in progress.

**Alternatives and decision.** The investigation evaluated different levels of rendering parallelism and considered further generator optimization. It retained a bounded, separately managed document-processing approach rather than adding more parallelism without evidence of benefit.

**Rationale.** Protect the interactive workload and provide fair waiting for document work while preserving the clinical and historical meaning of the generated documents.

**Trade-off.** Fair admission and waiting can increase the completion time of a particular document batch. Faster individual PDFs are not the sole optimization objective.

**Verification and outcome.** Controlled rendering and scheduling experiments supported the mechanism and document correctness in the evaluated scenarios. Mixed-workload ordinary-read latency improved in one synthetic comparison, while some document-batch completion times increased. The resulting design was adopted and included in the release. No uniform speedup or production capacity certification is inferred.

**Related reading.** [Document production](../docs/architecture.md#producing-documents); [C04 — Document processing: optimize the interactive experience, not only individual throughput](../engineering/case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput).

## D10 — One clinical canvas, reusable visual primitives

**Design origin.** The original dental and interaction design selected a single chart canvas, interactive vector graphics and reusable tooth templates. The December 2026 browser comparisons evaluated the cost of repeated graphics retrieval.

**Context.** A clinician needs a complete view of the mouth and precise interaction with individual surfaces.

**Alternatives and decision.** The original specification explicitly rejected separate arch tabs in favor of a single canvas. It also selected interactive vector graphics over static images and reusable templates over independent drawings for every tooth. Visual appearance and editable surfaces were treated as separate concerns.

**Rationale.** Keep the overall clinical context visible, reduce navigation effort and give each surface a reliable interaction target. Reusing visual primitives is compatible with distinct clinical tooth identities.

**Trade-off.** Reusable graphics require consistent geometry, notation and interaction contracts; rendering changes cannot be evaluated purely by appearance.

**Verification and outcome.** The December v1.0.2 controlled comparison verified matching chart geometry in five scenario pairs. In the mixed-dentition fallback scenario with simulated 300 ms request latency, chart readiness improved from 1,691 to 998 ms, and logical SVG requests fell from 54 to two. Each scenario was sampled once, not a population benchmark.

**Related reading.** [Chart loading and navigation](../docs/dental-chart.md#online-interaction); [C06 — Online navigation: diagnose, compare, improve, stop](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D13 — Maintain freshness rather than maximizing cache hits

**Design origin.** On December 4, 2026, the online-navigation investigation evaluated which repeated requests could be removed without compromising the freshness of clinical and financial information.

The v1.0.3 investigation considered suppressing repeated patient, encounter and treatment-catalog reads. The decision was to remove unnecessary early preference retrieval and share equivalent pending work while retaining fresh reads where complete freshness guarantees had not been established.

This is a documented choice not to apply an indiscriminate cache. It exchanges a modest possible reduction in network work for greater confidence that a new clinical or financial view uses relevant information. The resulting release reduced redundant reads without a demonstrated sustained additional navigation-speed gain over v1.0.2.

See [the online navigation case](../engineering/case-studies.md).

**Related reading.** [Freshness and efficiency](../docs/architecture.md#engineering-principles); [C06 — Online navigation: diagnose, compare, improve, stop](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D11 — Share a baseline catalog while preserving clinic-specific choices

**Design origin.** The catalog design compared full per-clinic duplication with a shared baseline and clinic-specific overrides. The latter was selected to avoid unnecessary duplication and simplify common-record maintenance.

**Context.** Standard diagnostic and treatment catalogs provide a useful starting point, but clinics need their own permitted customization and pricing.

**Alternatives.** The decision explicitly compared duplicating a complete catalog for every clinic with sharing a common baseline and recording only clinic-specific differences. Full duplication was rejected because of storage overhead and difficulty maintaining common records.

**Decision and rationale.** Preserve a common baseline and isolate permitted customizations. Localized clinical titles are handled as domain information rather than placing the entire catalog in static interface translations.

**Trade-off.** Resolution of the baseline and customized values requires dedicated tests. Historical treatment information must remain independent of later changes to the catalog.

**Verification and outcome.** Local catalog validation recorded ten passing browser tests, twelve passing frontend unit tests and eleven passing backend catalog tests. The public clinical workflow provides searchable baseline catalogs and authorized clinic-specific treatment management.

**Related reading.** [Diagnostic and treatment catalogs](../docs/clinical-care.md#catalogs); [Treatment catalog use](../docs/clinical-finances.md#treatment-plans-and-estimates).
