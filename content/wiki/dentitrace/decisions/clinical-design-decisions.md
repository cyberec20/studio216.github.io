# Clinical design decisions

## D22 — Separate longitudinal care from encounter evidence

**Design origin.** The June-to-August encounter and history plans differentiated ongoing treatment from a completed visit. On August 14, the clinical history design explicitly separated the patient profile, encounter capture and historical reading; subsequent decisions retained versions of treatment plans and consent records.

**Context.** Continuing care requires access to earlier information, but inherited information does not prove that a new clinical action occurred. Later edits to a plan or patient profile should not silently change a past record.

**Alternatives and decision.** The design rejected a combined editing surface for profile, encounter and prescription data. It selected explicit retrieval, encounter-specific recorded context, and separate historical reading. Treatment progression and visit closure remain distinct; a revised treatment has its own historical identity.

**Rationale and trade-off.** The design gives continuity without making today's information authoritative for yesterday. It requires explicit provenance and lifecycle rules instead of simple overwrite behavior.

**Verification and outcome.** Focused August/September evidence confirms separation of consultation context from mutable profile data. The November release records immutable treatment and consent revisions and exact document context. These records establish selected behaviors, not a jurisdictional legal certification.

**Related reading.** [Clinical care](../docs/clinical-care.md); [Historical fidelity](../docs/documents-and-history.md#historical-fidelity); [C01 — Historical clinical information: preserve the encounter, not today's preferences](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D20 — Delegate session work without conflating professional responsibility

**Design origin.** On August 5, 2026, encounter-specific invitations replaced a general dashboard delegation proposal. An August 24 attribution decision separated the acting participant from professional responsibility; the December FAQ (see the [official product FAQ](https://dentitrace.studios216.com/faq) for current wording) confirms the four-participant collaboration model.

**Context.** A clinician can need temporary assistance during one visit without changing the assistant's permanent clinic responsibilities.

**Alternatives and decision.** The owner-directed design replaced general dashboard delegation with encounter-specific invitations. Later attribution requirements separated the person performing an action from the professional responsibility and authorization associated with it.

**Rationale.** Collaboration should have a defined clinical context and should not erase the identity or responsibilities of the participants.

**Trade-off.** Parallel work across distinct forms requires clear communication and conflict handling. The released model does not promise synchronized co-editing of the same form.

**Verification and outcome.** The release supports one responsible clinician and up to three invited team members, subject to their applicable permissions. Targeted revision and invitation tests support the evaluated safeguards; the tests do not establish every possible attribution or concurrent-editing scenario.

**Related reading.** [Shared clinical sessions](../docs/collaboration.md#shared-clinical-sessions); [C02 — Clinical collaboration: divide tasks without conflating responsibility](../engineering/case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility).

## D06 — Preserve the recorded context of clinical documents

**Design origin.** The clinical document design required historical fidelity. October 28–29, 2026 decisions clarified that recorded encounter notation and the accepted consent document must survive subsequent changes in clinic settings.

**Context.** Clinic branding, professional profiles and language may change after a visit. Rendering an earlier acceptance from current information can misrepresent the historical record.

**Alternatives and decision.** Distinguish current previews from accepted artifacts and current clinic preferences from recorded encounter context. Preserve the captured patient, clinic, professional and document information, including the original accepted consent document when available.

**Rationale.** Later administrative or presentation changes should not silently replace the context associated with an earlier clinical decision or acceptance.

**Trade-off.** Historical fidelity requires retaining selected information and verifying record-specific provenance instead of rendering everything from the current profile.

**Verification and outcome.** Dedicated notation, consent lineage and frozen-document tests support the implementation. The [official product FAQ](https://dentitrace.studios216.com/faq) describes closed encounters as read-only with preserved context. See [documents and history](../docs/documents-and-history.md).

**Related reading.** [Historical fidelity](../docs/documents-and-history.md#historical-fidelity); [C01 — Historical clinical information: preserve the encounter, not today's preferences](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D05 — Separate tooth identity from presentation

**Design origin.** The early dental design established one canonical tooth identity (FDI) with mapped presentation. On October 28, 2026, the encounter-specific notation rule clarified which preference governs historical records.

**Context.** A different numbering convention must not change which tooth a professional recorded.

**Alternatives and decision.** The initial requirements specify one canonical FDI identity with mapped presentation, rather than independent identities. The later decision establishes that clinic defaults initialize a new encounter, but the encounter's recorded notation governs subsequent review and documents. Universal notation is a presentation of the same clinical identity.

**Rationale.** A preference change must not reinterpret a historical clinical record.

**Trade-off.** Mapping and document rendering must agree across active and historical views, increasing verification requirements.

**Verification and outcome.** The October 28–29 evidence includes an authenticated local historical PDF check for Universal notation. Focused notation and historical-context tests support the evaluated behavior. The released interface offers FDI and Universal choices. This demonstrates the tested behavior, not independent clinical certification.

**Related reading.** [Dental notation and charting](../docs/dental-chart.md#charting-model); [C01 — Historical clinical information: preserve the encounter, not today's preferences](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D25 — Unify scheduling while preserving professional control of time

**Design origin.** August 5–7, 2026 scheduling decisions explicitly compared separate calendar and availability surfaces with a unified view, and distinguished clinic-level scheduling rules from a professional's own protected time.

**Context.** Administrative staff need to book visits across clinicians without treating simultaneous appointments for different professionals as conflicts or acquiring unrestricted control of their calendars.

**Alternatives and decision.** The owner selected a unified monthly and daily experience with personal and clinic-wide views governed by permissions. The design rejected treating professional hard blocks as an administrative override. The common calendar and a custom multi-professional summary were selected rather than a paid resource-calendar dependency.

**Rationale and trade-off.** The result balances coordination and individual responsibility. Conflict handling and scope-aware navigation are more complex than a single calendar, but the user can work in one scheduling context.

**Verification and outcome.** August evidence records passing focused calendar and frontend checks. v0.70 records delegated booking, schedule integrity and live agenda updates. Current scheduling documentation describes the released workflow, rather than promising hidden reminder integrations.

**Related reading.** [Scheduling and appointments](../docs/scheduling.md); [D21 — Separate clinic context from professional and administrative authority](architecture-decisions.md#d21-separate-clinic-context-from-professional-and-administrative-authority).

## D07 — Keep findings distinct from proposed treatment

**Design origin.** The original clinical model distinguished treatment plans, individual visits and point-in-time charts. The November prosthesis design retained this distinction for observed prosthetic findings and proposed treatment.

**Context.** A treatment plan can span visits; an encounter represents a visit; the chart records clinical findings associated with a point in care.

**Decision.** Keep treatment plans, encounters and chart records distinct. The prosthesis decision expressly separates existing prosthetic findings in the chart from proposed treatment in the plan. Adding a service does not establish a clinical finding, and drawing a finding does not establish a financial transaction.

**Rationale.** Observed facts, proposed treatment and financial records answer different questions. Their relationships should not erase those distinctions.

**Trade-off.** The application must connect information without inventing clinical facts.

**Verification and outcome.** The prosthesis work records local browser, historical view, PDF, geometry and lifecycle tests. See [dental chart](../docs/dental-chart.md) and [clinical finances](../docs/clinical-finances.md).

**Related reading.** [Chart findings](../docs/dental-chart.md#charting-model); [Treatment plans](../docs/clinical-finances.md#treatment-plans-and-estimates).

## D08 — Capture professional judgment without inventing clinical rules

**Design origin.** On October 29, 2026, the owner resolved how orthodontic and pediatric forms should represent descriptive findings and measurements without introducing unapproved clinical rules.

**Alternatives and decision.** The owner retained descriptive orthodontic fields and existing quantitative measurements rather than introducing additional mandatory selections. Technical input ranges were not treated as diagnostic thresholds. The pediatric form also distinguished an explicitly known finding from an unknown one without rewriting historical data.

**Rationale.** A form-design improvement should not become an unapproved rule for professional judgment.

**Trade-off.** Structured fields help comparison, while descriptive fields retain clinical nuance; neither should be expanded mechanically.

**Verification and outcome.** The October record documents owner review of active and historical specialty forms and supported PDFs, plus focused validation. It does not establish independent clinical validation of every diagnostic scenario.

**Related reading.** [Specialty forms](../docs/clinical-care.md#clinical-forms); [Owner's clinical design intervention](../engineering/human-led-ai-development.md#evidence-of-human-direction).

## D09 — Recover previous information for a new decision

**Design origin.** On November 28, 2026, the prescription continuity intervention established voluntary medication retrieval and explicit professional review; the December 3 release FAQ (see the [official product FAQ](https://dentitrace.studios216.com/faq) for current wording) confirms this behavior.

**Context.** Re-entering medications at follow-up visits is repetitive, but an earlier prescription is not automatically a new instruction.

**Decision.** Permit voluntary retrieval of medications, quantities and instructions from the patient's latest valid previous prescription. The professional can edit the items and must review them before saving or generating the new PDF. The prior record remains separate.

**Rationale and trade-off.** Reduce repetition without transferring authority from an earlier professional decision. The explicit review step is part of the assistance, not unnecessary friction.

**Verification and outcome.** The local acceptance record includes 136 backend cases, 56 frontend cases and nine synthetic browser scenarios. These support the evaluated retrieval and editing behavior, not medication appropriateness. The [retrieval FAQ](../docs/faq.md#can-i-retrieve-information-from-an-earlier-visit) describes the review requirement.

**Related reading.** [Previous information and prescription review](../docs/clinical-care.md#reuse-of-previous-information); [Retrieval FAQ](../docs/faq.md#can-i-retrieve-information-from-an-earlier-visit).

## D26 — Make unsaved clinical work an explicit semantic state

**Design origin.** On August 3, 2026, the owner directed a common semantic change-detection contract for clinical forms and the odontogram, rather than relying on partial field comparisons or the existence of an input event.

**Context.** Clinical editing may include additions, removals and restoration of earlier values. A button or warning that treats every click as a change, or ignores an actual unsaved change, cannot reliably guide the professional.

**Alternatives and decision.** The design chose comparison against persisted content, updating the baseline after save and clearing the changed state only when the saved content is restored. It preserved the distinction between graphical findings and automatically creating specialty records.

**Rationale and trade-off.** Correctly identifying an unsaved clinical change is a domain requirement. Reusing semantic comparisons reduces inconsistent behavior across forms, but each form still needs its own coverage.

**Verification and outcome.** The August decision required separate backend, frontend and browser checks and explicit skips where preconditions were missing. The released UI retains save/discard behavior; the historical record does not establish exhaustive coverage of all editing sequences.

**Related reading.** [Clinical care](../docs/clinical-care.md); [Verification and regression](../engineering/verification-and-regression.md); [D07 — Keep findings distinct from proposed treatment](clinical-design-decisions.md#d07-keep-findings-distinct-from-proposed-treatment).

[Clinical care](../docs/clinical-care.md) · [Engineering case studies](../engineering/case-studies.md)

## From a design decision to a clinical task

The decisions above explain why a historical record retains its context, why a finding differs from proposed treatment, and why delegated work does not transfer professional responsibility. For practical guidance see [dental chart](../docs/dental-chart.md), [documents and history](../docs/documents-and-history.md) and [collaboration](../docs/collaboration.md).
