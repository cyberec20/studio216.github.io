# Knowledge and context management

## Why context is an engineering asset

A long-lived project contains more than source files. Requirements, rejected alternatives, recorded decisions, interfaces, test results, deployment artifacts and earlier corrections determine the meaning of a proposed change. An assistant that sees only a local snippet may produce a technically plausible answer that conflicts with another part of the system.

The working method uses several complementary ways of retrieving that context. The original requirements and decision records explain intent; source inspection establishes present implementation; test and release records establish the evaluated outcome.

## A complementary retrieval model

Later DentiTrace records explicitly document a Knowledge Accordion workflow combining Graphify, Codebase Memory and CocoIndex. The tools provide different views of the project: relationships among components, structured codebase navigation, and focused semantic retrieval. They help recover relevant dependencies and prior decisions rather than rely exclusively on conversation memory.

The November collaboration, payment-provider transition and document-processing work record the use of these tools (see [clinical collaboration](case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility), [payment-provider transition](case-studies.md#c05-payment-provider-transition-preserve-business-meaning) and [document processing](case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput)). The March QA protocol predates that recorded combination. The current toolset is therefore not attributed to every stage of the project.

## From retrieval to engineering judgment

A retrieved relationship is a lead, not proof of runtime behavior. The process cross-checks relevant source, consumers, requirements and tests. Historical plans must be reconciled with the release before they can be used as current authority.

For a clinical-document change, the relevant context can include the encounter's historical meaning, the interface that requests the document, shared rendering behavior and the existing document tests. For a change to navigation, it can include the patient workspace, clinical permissions, related data reads and the consequences of refreshing or retaining information.

The October specialty-form work illustrates this distinction (see [D08 — professional judgment](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)). A shared navigation control affected several views, so the investigation considered those consumers before changing keyboard behavior and verified the real interface afterward.

## Continuity and limitations

Records of completed work and artifact identity allow a later intervention to recover the exact reference state rather than repeat a previous investigation blindly. This is particularly useful when a conversation or implementation session is interrupted.

Knowledge indexes are aids to investigation. They can contain stale entries, miss relationships or produce incomplete results. Refreshing an index does not prove correctness. A material decision still needs to be grounded in authoritative requirements, current source and appropriate verification.

See [specification-driven engineering](specification-driven-engineering.md) and [verification and regression](verification-and-regression.md).
