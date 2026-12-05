# Implementation governance

## Change the intended behavior, not everything nearby

The March QA protocol documents a surgical implementation approach: inspect potential side effects before editing, preserve unrelated workflows, and stop to explain unexpected scope expansion. Later planning added explicit change boundaries, acceptance criteria and verification evidence.

In practice, an intervention should have a bounded purpose, a reference state, a defined change set and observable acceptance conditions. Existing work must not be overwritten merely because an agent encounters it during a new task.

## A documented corrective intervention: October 30

An earlier audit introduced additional behavior into an existing multilingual treatment-catalog workflow. The change exceeded the authorized functional scope and an existing browser test failed.

The owner directed a narrow restoration, rather than accepting the change as an incidental improvement. The AI-assisted correction restored the relevant source against the reference revision, retained unrelated changes and verified the existing workflow again. The local rebuild and service checks formed part of the verification. See [C03 — scope deviation and correction](case-studies.md#c03-correcting-an-agents-scope-deviation).

The lesson is not that audit recommendations should be ignored. It is that a recommendation and authorization to change product behavior are different things. A material change should be assessed in its own context and approved before it becomes part of the product.

## Decisions have different levels of authority

A requirement can express a goal. An agent can propose an implementation. An owner decision can approve a material trade-off. A test can prove a scenario. A release authorization can permit deployment. These are different authorities.

The October specialty expansion illustrates the distinction: approval of representative forms was not permission for unrelated changes or evidence of every technical criterion. The design review kept owner visual acceptance distinct from implementation and technical closure. See [D08 — professional judgment](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules).

## Proportional control

The August UI replan removed work that already existed and reconciled evidence before initiating new changes ([D17 — reconcile before planning](../decisions/evolution-and-tradeoffs.md#d17-reconcile-before-planning-new-work)). The December optimization used focused source differences and reused relevant previous test evidence ([C06 — online navigation](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop)).

The purpose of these controls is to make delegated work reliable, not to create administrative activity for its own sake. A narrow change calls for a narrow investigation and appropriately targeted verification; a broad shared contract requires more extensive evidence.

See [verification and regression](verification-and-regression.md) and [case studies](case-studies.md).
