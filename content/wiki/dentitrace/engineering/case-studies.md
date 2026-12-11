# Case studies — decisions under human direction

These cases summarize dated product decisions, implementation results and release checks. The original evidence remains private; the related links lead to public summaries of the decisions and workflows. The owner contribution is identified where supported; AI-assisted execution is not represented as manually authored work. Metrics describe their particular test environments.

## C03 — Correcting an agent's scope deviation

**Problem.** An audit-led intervention changed the behavior of an existing treatment-catalog translation workflow beyond the authorized scope. The previous browser test failed.

**Human intervention.** On October 30, the owner directed restoration of the affected behavior rather than approving an unrelated functional redesign.

**AI-assisted work and control.** The correction compared the modified files against the reference revision, restored only the out-of-scope behavior and preserved unrelated work. The previous workflow was used as a verification oracle rather than rewriting it to accept the new behavior.

**Evidence.** The October 30, 2026 corrective intervention compared the affected code to the previous revision, restored the original workflow, repeated the failing browser test and verified the local rebuild. The test passed after restoration.

**Outcome and lesson.** An agent's improvement proposal is not itself authority to change a product. Effective orchestration requires the ability to reject a result, recover the baseline and establish that the correction preserved the intended behavior.

**Separate visual and technical acceptance.** In October, the owner approved a specialty-form design preview, then inspected active and historical forms in the implemented application. The owner retained descriptive orthodontic fields and clarified that the visual preview and the working product were distinct acceptance surfaces. The historical technical evidence records its own limits, including a writing scenario not executed at an earlier stage. Visual agreement did not automatically close engineering verification.

**A recurring governance practice.** In August, the owner removed already implemented work from a UI plan after repository reconciliation. On October 29, the owner explicitly narrowed the clinical audit intervention to the useful, verified scope. The next day's correction demonstrates the same distinction between authorized work and an agent's suggestion. These events are different interventions, not one continuous incident. See [C09 — controlled audit scope](#c09-transactional-integrity-and-controlled-audit-scope).

**Related reading.** [Owner-directed correction](implementation-governance.md#a-documented-corrective-intervention-october-30); [Reference and regression tests](verification-and-regression.md#test-against-the-reference).

## C07 — Structured thinking in product decision-making

**Problem.** In August 2026, a new clinic could have fictional demonstration activity but no genuine operational records. A dashboard that always displays something could mislead clinicians or recipients of exported reports.

**Alternatives and decision.** The August 14 Six Hats review separated facts, user perception, risks, benefits, alternatives and disposition. The associated Design Thinking review identified two distinct user jobs: inspect actual clinic activity and learn the product without patient data. Silent fallback, mixed totals and redundant separate pages were rejected. Explicit real/demo selection and labeled fallback were adopted.

**Human direction and AI-assisted analysis.** The dated records establish the project decision and structured analyses. They do not establish that the owner personally wrote every analytical step. The owner-led process used the resulting alternatives and constraints to direct implementation. The August 15 DataViz review connected analytical questions to units, origin, currency, meaningful color and consistency between screen and report.

**Evidence and outcome.** September release records show the statistics and audit surfaces, and v1.0.3 specifically preserves the resolved statistics query for export. The August review's proposed checks are not all claimed to have been executed. A later correction explicitly kept real and demonstration data distinct. The result is a product decision grounded in trust, not merely an attractive chart.

**Lesson.** Structured thinking has engineering value when its conclusions become requirements, explicit rejected alternatives and observable acceptance conditions.

**Related reading.** [D24 — analytics meaning and origin](../decisions/product-vision-and-scope.md#d24-design-analytics-around-the-meaning-and-origin-of-data); [Structured thinking and decision-making](structured-thinking-and-decision-making.md); [Financial statistics](../docs/clinical-finances.md#financial-statistics).

## C02 — Clinical collaboration: divide tasks without conflating responsibility

**Problem.** A responsible clinician may need assistance during a visit. Multiple participants should be able to work without confusing who performed an action or treating a temporary invitation as unrestricted authority.

**Decision.** The August session-collaboration decision establishes the responsible clinician plus up to three invited participants. A later recorded attribution decision distinguishes acting, saving, professional responsibility and authorization. The attribution design establishes intended responsibilities, not proof that every proposed attribution detail was delivered.

**AI-assisted work and control.** Later implementation added revision-aware clinical updates and relevant notifications, with tests for invitation and record lifecycle behavior. The [official product FAQ](https://dentitrace.studios216.com/faq) describes coordinated parallel work across forms rather than synchronized real-time co-editing of the same form.

**Evidence and limits.** November 2026 backend and frontend tests evaluated concurrent-editing safeguards; they did not constitute full acceptance by two professionals working together. The release establishes the user-facing collaboration model, not a guarantee that all simultaneous edits will be preserved.

**Outcome and lesson.** Define collaboration by its responsibilities, permissions and observable interaction model before treating it as a technical synchronization problem.

**Broader authority model.** The June administrative and clinical authority plan and August refinements distinguish permanent clinic membership, administrative work, temporary clinical access and professional responsibility. Subsequent release checks addressed changes in context after invitation revocation. The November implementation includes revision-aware safeguards and synchronous specialty persistence with isolated database tests. These are bounded technical checks, not an unrestricted multi-user certification. See [D21 — clinic context and authority](../decisions/architecture-decisions.md#d21-separate-clinic-context-from-professional-and-administrative-authority).

**Related reading.** [D20 — Delegate session work without conflating professional responsibility](../decisions/clinical-design-decisions.md#d20-delegate-session-work-without-conflating-professional-responsibility); [Coordinated editing](../docs/collaboration.md#coordinated-editing).

## C01 — Historical clinical information: preserve the encounter, not today's preferences

**Problem.** The same patient can have several visits, and clinic identity, language and tooth notation may change between them. A historical PDF should not reinterpret the earlier record.

**Decision.** On October 28–29, 2026, the historical-document design established the recorded encounter notation as authoritative and distinguished accepted consent documents from current previews. The owner resolved the notation rule. The earlier clinical engine specification had already established the importance of encounter snapshots and document attribution.

**AI-assisted work and control.** The intervention reconciled the source paths responsible for chart display and document generation, retained the canonical tooth identity and checked that the selected encounter's recorded presentation was used.

**Evidence.** The local October validation exercised three Chromium scenarios and examined a nine-page historical PDF with the intended notation. The accepted document and its recorded context were evaluated separately from mutable clinic information.

**Outcome and lesson.** Historical fidelity is a domain requirement, not merely a rendering preference. A convenient default must not override a recorded clinical choice. The evidence is local and focused, not universal clinical acceptance.

**Longitudinal design.** The August clinical-history review asked what belongs to the patient, what was used during today's visit, and what was recorded historically. It explicitly separated these surfaces rather than combining them. Later treatment and consent revision work preserved distinct versions instead of silently rewriting prior care. This connects the October notation correction to a longer evolution of clinical meaning, not an isolated PDF fix. See [D22 — longitudinal care](../decisions/clinical-design-decisions.md#d22-separate-longitudinal-care-from-encounter-evidence).

**Related reading.** [D05 — Separate tooth identity from presentation](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation); [D06 — Preserve the recorded context of clinical documents](../decisions/clinical-design-decisions.md#d06-preserve-the-recorded-context-of-clinical-documents); [Historical document behavior](../docs/documents-and-history.md#historical-fidelity).

## C08 — Differential regression investigation

**Problem.** During the October–November 2026 payment correction work, 19 failing clinical tests created a risk of attributing unrelated failures to the current change.

**Method.** Compare the same failing checks with an earlier source revision, isolate the effect of changes in test doubles and fixtures, and distinguish database-laboratory incompatibility from application behavior. Do not change a working business contract merely to make a test green.

**Human direction and AI-assisted work.** The owner's standing scope and no-regression requirements constrained the investigation. The records document baseline comparison, temporary in-memory counterchecks and targeted independent functional tests. They do not identify the owner as the manual author of those technical experiments.

**Evidence.** All 19 failures were reproduced before the payment correction. At the November 3 reconciliation, three original checks passed, while 16 still failed with their original fixtures. A temporary countercheck of the treatment-search test file passed 13 of 13 without editing its stored tests. A separate financial integration run recorded 39 passes and two laboratory incompatibilities. The historical document explicitly withheld full clinical acceptance and retained focused follow-up checks.

**Outcome and lesson.** A failed test is evidence to investigate, not automatically a new product defect. Comparing the reference, candidate and test environment avoids both false regressions and false claims of correctness.

**Related reading.** [Verification and regression](verification-and-regression.md#test-against-the-reference); [C03 — correcting an agent's scope deviation](#c03-correcting-an-agents-scope-deviation).

## C09 — Transactional integrity and controlled audit scope

**Problem.** Selected clinical cancellations and removals need accountable reasons and consistent records, including when a database operation fails or two authorized requests compete.

**Decision and human intervention.** The October design bound the covered clinical action to its audit entry. On October 29, the owner explicitly retained the useful manual clinical scope and rejected expansion into unrelated operations merely because an inventory identified possible targets.

**AI-assisted work and verification.** The implementation exercised rollback behavior, selected concurrent appointment cancellation and localized browser interactions in isolated environments. Broader candidate findings remained read-only rather than becoming implicit authorization to modify more code.

**Evidence.** The October receipt reports 25 passing isolated PostgreSQL checks and six Chromium scenarios, including a simulated failure followed by retry. A subsequent reconciliation recorded 652 passing Python tests without exclusions. The receipt expressly distinguishes helper-level transaction checks from complete HTTP coverage of every clinical operation.

**Outcome and lesson.** A strong audit design is not a promise of universal audit coverage. It is a precise invariant for the operations in scope, with known limits and explicit authority for expansion.

**Related reading.** [D23 — consistent clinical changes and audit evidence](../decisions/architecture-decisions.md#d23-keep-clinical-changes-and-their-audit-evidence-consistent); [Implementation governance](implementation-governance.md).

## C05 — Payment-provider transition: preserve business meaning

**Problem.** Moving from one payment provider to another affects checkout, subscriptions, access periods and historical purchases. A provider migration is not complete simply because checkout opens.

**Decision.** The early payment requirements establish a common commercial layer and provider adapters. The November migration preserved the meaning of verified payment, subscription cancellation, paid periods and refunds as Paddle became the active provider.

**AI-assisted work and control.** The implementation was compared against existing commercial behavior and checked through targeted tests and sandbox scenarios. Historical records distinguish actual provider responses from proposed behavior and unexecuted journeys.

**Evidence.** A November 23 campaign recorded 945 backend tests, 196 frontend tests and three isolated PostgreSQL checks passing. The campaign did not repeat every possible commercial journey. Checkout availability was checked at public release; no claim is made here that all Live purchases, renewals or refunds were tested.

**Outcome and lesson.** Design abstraction around the business contract rather than a vendor name. Preserve the evidence and limitations of each tested commercial scenario.

**Commercial continuity.** The release records distinguish scheduled cancellation, immediate termination, and the recovery of a still-valid paid period. The provider transition was judged against these business meanings rather than the appearance of checkout alone. Historical commercial scenarios are not a statement that every historical plan remains available for purchase.

**Related reading.** [D15 — Design for payment-provider change](../decisions/commercial-design-decisions.md#d15-design-for-payment-provider-change); [D16 — Preserve the meaning of a paid period](../decisions/commercial-design-decisions.md#d16-preserve-the-meaning-of-a-paid-period); [Subscription behavior](../docs/clinic-and-account.md#subscription-and-trial).

## C04 — Document processing: optimize the interactive experience, not only individual throughput

**Problem.** Document generation and ordinary practice interaction have different workloads. Maximizing simultaneous rendering is not necessarily the best way to protect responsiveness for several clinics.

**Decision.** The owner-authorized November 27 intervention evaluated rendering parallelism and retained bounded, fair document processing. Higher parallelism and further generator optimizations were not adopted without sufficient evidence.

**AI-assisted work and control.** The candidate was compared with an earlier implementation in synthetic document and mixed-workload scenarios. Generated document content and behavior were checked, and earlier unaffected tests were retained.

**Evidence.** In the recorded mixed synthetic workload, the 95th-percentile response time for ordinary reads (P95) decreased from approximately 88.4 to 16.0 ms, while last-document completion increased from approximately 643 to 1,091 ms. The lab used simplified documents and accelerated baseline retries, so the numbers are mechanism evidence, not production latency predictions.

**Outcome and lesson.** The objective was fair access to document work and protection of interactive operations. The investigation did not establish uniformly faster PDFs. A useful engineering decision can accept a measured cost in one dimension to protect a more important objective in another.

**Broader workload architecture.** The late-November release work also separated workload classes and reconciled operational recovery and fairness with the existing interactive contract. The owner authorized progressive adoption, while the historical register explicitly withheld full capacity certification. The PDF comparison above is evidence of a particular mechanism, not proof of a maximum number of concurrent clinics.

**Related reading.** [D12 — Separate document processing from ordinary clinical interaction](../decisions/architecture-decisions.md#d12-separate-document-processing-from-ordinary-clinical-interaction); [Document workflow](../docs/architecture.md#producing-documents).

## C10 — Controlled production delivery

**Problem.** Launching a system with existing clinical, membership and commercial history requires more than a successful application build.

**Decision and human direction.** The owner authorized a controlled migration and staged release, preserving the existing records and persistent documents. Production delivery was kept distinct from local implementation acceptance. Subsequent optimization candidates were deployed incrementally rather than changing the entire stack for each UI improvement.

**AI-assisted work and verification.** The release process compared source and candidate artifacts, verified migration and service readiness, and checked public HTTPS, authentication and checkout availability. The owner performed the authorized server-side release steps. The record distinguishes availability checks from actual financial transaction acceptance.

**Evidence and limits.** The December 4 v1.0.0 release record documents migration without data loss, public access and authentication checks. The December 5 v1.0.3 changelog records intermediate and final UI candidates checked in production on December 4. These are specific release observations, not a certification of all future workloads or all Live purchase and refund journeys.

**Outcome and lesson.** A product becomes operational through controlled delivery, not a version label. Acceptance should identify what was deployed, what was actually checked and what remains outside the evidence.

**Related reading.** [Production readiness](production-readiness.md); [C06 — online navigation](#c06-online-navigation-diagnose-compare-improve-stop).

## C06 — Online navigation: diagnose, compare, improve, stop

**Problem.** After public launch on December 4, the owner observed sluggish online navigation. Local development had not made the cumulative cost of sequential and redundant requests equally apparent.

**Human intervention.** The owner requested targeted improvement without disrupting previously verified clinical workflows. Success meant improving the actual online experience, not indiscriminately changing every source of delay.

**AI-assisted work and control.** The v1.0.1 investigation preserved the patient workspace during tab transitions and coordinated independent reads. The v1.0.2 work reused chart graphics and improved initial chart loading. The v1.0.3 investigation removed an unnecessary early preferences request while retaining fresh reads for clinical and financial information.

**Controlled comparison.** At 300 ms simulated request latency, the v1.0.2 mixed-dentition fallback scenario changed as follows:

| Measure | Reference v1.0.1 | Candidate v1.0.2 |
| --- | ---: | ---: |
| First chart readiness | 1,691 ms | 998 ms |
| Reopening readiness | 993 ms | 690 ms |
| Logical SVG requests | 54 | 2 |

Chart geometry matched in the tested pairs. The comparison used one sample per scenario, synthetic records and compiled frontend builds; it is not a statistical production benchmark.

**Production observation.** The deployed v1.0.3 read-only browser check observed both openings of a mixed chart with 52 tooth representations and 260 interactive surfaces, preservation of the patient header across five transitions, and no early clinical-preference request on patient entry.

**Stopping decision.** The last candidate removed unnecessary work, but additional sustained latency improvement over v1.0.2 was not demonstrated. The investigation retained freshness-sensitive reads rather than introducing an unsupported general cache. The owner consolidated the cumulative version as v1.0.3.

**Outcome and lesson.** Effective optimization includes knowing when further intervention is not justified. The strongest result is the combination of measured improvement, preservation of clinical meaning, and explicit limits on the claim.

**Related reading.** [D10 — One clinical canvas, reusable visual primitives](../decisions/architecture-decisions.md#d10-one-clinical-canvas-reusable-visual-primitives); [D13 — Maintain freshness rather than maximizing cache hits](../decisions/architecture-decisions.md#d13-maintain-freshness-rather-than-maximizing-cache-hits); [D19 — Balance efficiency with clinical correctness](../decisions/evolution-and-tradeoffs.md#d19-balance-efficiency-with-clinical-correctness); [Comparison methodology](verification-and-regression.md#test-against-the-reference).

## C11 — Semantic odontogram design

**Problem.** A dental chart needs to communicate clinical findings, not only display graphical marks. A prosthetic appliance observed in the mouth has a different meaning from a proposed service.

**Decision and human direction.** The March requirements separated canonical tooth identity from displayed notation. The May refinement preserved the existing geometry and interaction contract. In November the owner selected three canonical prosthetic representations, allowed documented natural or implant supports, and required that adding a planned service not automatically change observed chart findings.

**Alternatives and AI-assisted work.** The recorded design rejected inferring clinical support from proximity, automatically deleting incompatible findings, and treating chart marks as billing events. Structured reviews using Six Hats, Design Thinking and a Council of analytical perspectives were propagated into requirements and verification. Implementation extended the existing chart and historical rendering contract.

**Evidence.** November evidence records 22 passing focused domain and compatibility tests and a 45-test extended set at the cited implementation stage. Other targeted checks evaluated graphical selection and supports. These are software checks, not proof of clinical diagnostic accuracy.

**Outcome and lesson.** A domain model should preserve clinical meaning across interaction, persistence and documents. Visual fidelity and semantic correctness are distinct obligations.

**Related reading.** [D05 — tooth identity](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation); [D07 — findings and treatment](../decisions/clinical-design-decisions.md#d07-keep-findings-distinct-from-proposed-treatment); [Dental chart](../docs/dental-chart.md).

## Find cases by the question they answer

For historical fidelity, start with C01; for shared clinical work, C02; for the limits of an agent's interpretation, C03; for online navigation and measured changes, C06. Each case retains its original evidence and boundaries. The [verification guide](verification-and-regression.md) explains how to interpret different types of checks.
