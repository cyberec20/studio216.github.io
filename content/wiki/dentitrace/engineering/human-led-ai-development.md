# Human-led AI development

## The working relationship

The project owner is responsible for setting direction and accepting material product decisions. AI assistants are engineering collaborators: they can investigate a codebase, propose solutions, implement changes, run tests and prepare documentation. They do not replace the owner's authority over product scope, clinical representation, commercial policy or release.

The distinction matters because an apparently correct implementation can still violate the intended requirement. An agent may optimize the wrong outcome, broaden the scope, mistake a historical plan for current code, or infer a completion status from incomplete evidence.

## From intent to verified outcome

| Stage | Human responsibility | AI-assisted contribution | Control |
| --- | --- | --- | --- |
| Discover | Define the problem and desired product behavior | Analyze prior work and alternatives | Reconcile requirements with the actual system |
| Decide | Resolve material product and engineering trade-offs | Explain alternatives and consequences | Record rationale and boundaries |
| Specify | Approve the intended behavior and permitted scope | Translate decisions into tasks and acceptance criteria | Check traceability and dependencies |
| Implement | Authorize the intervention | Modify the selected artifacts and build tests | Compare changes against the approved scope |
| Verify | Challenge discrepancies and evaluate acceptance | Execute relevant tests, comparisons and diagnostics | Require observable results and preserve negative evidence |
| Release | Decide whether to consolidate and deploy | Prepare artifacts, instructions and verification | Confirm the actual released state |

This model is a retrospective synthesis of documented practice, not a claim that the same sequence was followed identically on every task.

## Evidence of human direction

During the October specialty-form review ([D08 — clinical judgment](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)), the owner expressly resolved whether to retain descriptive orthodontic fields and measurements or introduce additional structured selectors. The decision preserved clinical meaning and narrowed the implementation. The owner also inspected representative forms and documents; the record kept visual acceptance distinct from technical closure.

On October 30, an audit-driven change introduced behavior beyond the authorized task and disrupted an existing catalog workflow. The owner directed a narrow restoration. The correction was verified against the previous source and existing workflow tests. See [C03 — correcting an agent's scope deviation](case-studies.md#c03-correcting-an-agents-scope-deviation).

In December, the owner reported that navigation felt slow online. The investigation moved from observation to measured comparisons, selective optimization and verification of the deployed frontend. The final incremental change was retained for its reduction in unnecessary work, not presented as a new speed breakthrough. See [C06 — online navigation](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## What the method demonstrates

The professional contribution is not measured by the number of manually typed source lines or prompts sent. It is demonstrated by problem formulation, decision quality, the ability to challenge output, and control over the transition from requirements to tested operational behavior.

These records do not establish that all verification was performed by an independent human reviewer or that AI output was infallible. They show a process in which the owner can reject, redirect and require evidence for AI-assisted work.
