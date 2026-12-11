# Specification-driven engineering

## Requirements as a hierarchy

The original requirements were split into complementary documents: a reusable SaaS foundation, a dental product specification, a clinical engine specification, a payment specification and UX principles. This separation distinguishes product intent from domain behavior, commercial rules and interaction design.

A requirement should say what outcome the product needs and which constraints must hold. A design decision explains a selected approach. A plan turns that decision into bounded work. An acceptance criterion describes how its outcome can be observed. Implementation evidence demonstrates what was actually achieved.

The March QA protocol already documented a definition of done, selective verification and a stop-and-explain rule for unexpected scope expansion. Later planning introduced explicit records connecting decisions, tasks, acceptance criteria and verification.

## From requirement to proof: historical notation

| Layer | Example |
| --- | --- |
| Product requirement | Support dental charting with internationally meaningful notation |
| Domain contract | Keep a canonical tooth identity and map presentation conventions |
| Dated decision | Preserve the encounter's own notation in later historical review |
| Implementation | Resolve active and historical chart context consistently |
| Acceptance | Verify the chosen notation in the actual historical view and corresponding PDF |
| Evidence boundary | A passing local scenario proves the tested record, not every clinical document in production |

This chain is stronger than a checklist stating that a notation feature exists. See [D05 — tooth identity and notation](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation) and [C01 — historical clinical information](case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## Later structured governance

By the August and October planning records, SpecForge is explicitly used to check relationships among scope, decisions, tasks, acceptance criteria and evidence. Its role is governance and traceability; it is not a clinical oracle, nor a substitute for executable tests.

An illustrative prototype, a completed task status and a passing validator are different artifacts. The specialty-form work ([D08 — professional judgment](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)) shows that human visual review could pass while technical closure remained open. They also document the need to distinguish a planning illustration from actual application code and to repair a genuine keyboard-focus problem rather than dismiss it as a validation artifact.

## Keep the specification honest

When inspection shows an item already implemented, replan the work around the actual remaining requirement. When a historical proposal is superseded, retain it as historical context rather than imply that it describes the release. Do not rewrite an acceptance condition merely to pass a test.

The purpose of the process is to reduce ambiguity between human direction and delegated execution, not to maximize the number of administrative records. The level of governance should match the risk and complexity of the change.

See [decision evolution](../decisions/evolution-and-tradeoffs.md) and [verification](verification-and-regression.md).

## A criterion needs a matching check

For example, a historical record should retain its own tooth notation when a clinic later changes its preference. A check can compare the same fictional encounter before and after the preference change, then compare its displayed notation and document presentation. This illustrates the link from requirement to evidence; it does not establish the correctness of every historical document. See [verification and regression](verification-and-regression.md).
