# Verification and regression

## Evidence is not interchangeable

The project separates different kinds of proof. Reading code establishes what the implementation intends to do. Unit tests evaluate focused rules. Integration tests evaluate interactions with other components. Browser tests evaluate actual user-facing behavior. Document comparisons evaluate rendered content and geometry. Production observations establish selected deployed behavior under actual conditions.

No single category substitutes for the others.

| Evidence type | Question it can answer |
| --- | --- |
| Source and change comparison | Did the intervention alter the intended component and preserve unrelated source? |
| Unit or contract test | Does the selected rule behave as specified in the evaluated inputs? |
| Integration test | Do the selected components cooperate with realistic persistence or service boundaries? |
| Controlled browser comparison | Does the visible behavior differ between reference and candidate under defined conditions? |
| Human visual inspection | Are the reviewed forms and documents acceptable to the owner? |
| Production spot check | Is the released artifact running and does the observed workflow behave as expected? |

## Test against the reference

The December 4 navigation work used compiled reference and candidate frontend bundles under the same synthetic data and request-delay conditions. The tests measured selected behavior, including preservation of chart geometry and the number of repeated requests. The comparison and its limits appear in [C06 — online navigation](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

A regression means a previously supported behavior has deteriorated. A failing test does not automatically prove the current change caused it. The December records include cases in which the same failure was reproduced on the reference. These were classified separately from candidate-specific failures rather than hidden or counted as new passes.

The opposite distinction is equally important: a new test for a stronger requirement can fail on the old baseline because the improvement did not previously exist. That failure is not necessarily a defect in the earlier release.

## Preserve the scope of a result

November 2026 commercial validation recorded passing unit and frontend suites, isolated database checks and sandbox evidence ([C05 — payment-provider transition](case-studies.md#c05-payment-provider-transition-preserve-business-meaning)). It also distinguished unexecuted provider journeys from those verified. The document-processing experiments reported favorable behavior for some measurements and unfavorable behavior for others ([C04 — document-processing trade-offs](case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput)).

These records show why test counts and a single successful benchmark cannot be presented as universal proof. Repeated executions may overlap, and synthetic results cannot be relabeled as production measurements.

## Acceptance and independence

Verification should challenge the implementation using observable behavior, comparisons and existing contracts. Where a separate human reviewer or independent specialist was not involved, the evidence must not be described as an independent third-party audit.

The project uses automated and human acceptance where appropriate. It does not claim clinical, accessibility, security or performance certification merely because focused tests or internal validators passed.

See [production readiness](production-readiness.md) and [case studies](case-studies.md).

## What each type of evidence can establish

A contract test checks a defined behavior under its inputs. A browser check observes a specific interaction. A document comparison checks the intended content and presentation of a selected artifact. A production observation concerns a particular deployed version, journey and conditions. Do not substitute one for another or infer an exhaustive guarantee from any single passing check.
