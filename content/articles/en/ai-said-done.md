# AI Said “Done”. The Product Had a Different Opinion

If you work with coding agents, you probably recognize the scene: the terminal keeps moving while the agent opens files, analyzes the project, writes code, and runs tests. When it finds errors, it fixes them and moves to the next task.

Sometimes it worked for ten minutes; other times, half an hour or more. I could step away and return to find several files changed, new components created, and another phase marked complete.

It was difficult not to feel that I was watching the future. The product seemed to be making progress without constant intervention from me. Technically, it was progressing.

The problem appeared when I opened the application.

I did not find a disaster; in fact, that would have been easier to detect. There were screens, working flows, reasonable components, and green tests. The agent had built a plausible interpretation of what I had asked for.

Yet there was still a distance between **“the task is done”** and **“the feature is actually complete inside the product.”**

The difference between those two statements changed the way I work with agents.

## “Done” is not a sufficient technical state

An agent can complete its plan, execute every expected step, and even write tests that pass. These are signs of progress, not necessarily of acceptance.

In engineering, [NASA separates verification from validation](https://www.nasa.gov/reference/5-4-product-validation/): verification provides evidence that **the product was built right** against defined requirements, while validation asks whether **the right product was built** for the user’s expectations and intended operating environment.

AI-generated software has the same boundary. A test may show that a function returns the expected value; another may confirm that an endpoint responds correctly. That matters, but a different question remains: **can the user complete the task in the way the product was meant to support?**

That question rarely fits inside one green line of continuous integration (CI) results.

I had already observed something similar when moving [from an idea to a functional product](/articles/en/from-idea-to-functional-product/): a first implementation can be valuable without yet being an accepted product.

## The agent can close its interpretation, not necessarily your intent

The agent was not starting from a vague request. It had a product requirements document (PRD), documentation, project files, and rules. The work was also divided into phases: read the specification, plan, implement, run tests, and mark tasks complete.

For a while, I trusted that context, planning, and tests would be enough to keep the product aligned.

They helped a great deal, but they did not cover everything.

Some parts of intent only become visible when the product is used. A document can define users, permissions, screens, actions, and rules. Walking through the flow raises new questions: should this action happen here or one step earlier? Will the user understand what to do next? Is the information sufficient to make a decision?

We also need to look beyond the ideal case: what happens if something fails? Is the feature integrated with what came before or merely sitting beside it? Does it solve the complete problem or only its most obvious part?

A specification reduces ambiguity; use reveals the ambiguity that remains.

That is where I understood something important: **an agent can correctly complete its interpretation of the context and still fall short of the product’s full intent.**

## Green tests can be correct and still be insufficient

A test can only verify what has been expressed as a verifiable condition. Its result may be correct; what is missing may be a condition nobody included.

[GitHub’s guidance for reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) recommends starting with automated tests and static analysis, then checking that the change fits the project’s purpose, requirements, and architecture.

The risk appears when the same loop produces interpretation, implementation, and test. The model may read a requirement, interpret it partially, build according to that reading, and generate tests that show **its own interpretation** works.

The circle can close perfectly and still be incomplete.

That is why I treat a green result as one piece of evidence inside a larger decision. To accept the feature, I need to compare it with the requirement and the outcome the user must be able to achieve.

## The distance between “it works” and “it works as it should”

When I reviewed the product, the gaps were rarely dramatic. Some features reached a certain point and stopped; others covered the basic case but not everything the real workflow required. Some actions existed technically and still did not fit into the full experience.

This class of problem is harder to detect precisely because **almost everything looks reasonable**.

A broken screen demands attention. A flow that almost works can survive several cycles before anyone notices what is missing.

Imagine a feature that exports a reviewed document: the test confirms that a file is generated. But if the result omits an annotation the user needs to locate a change, is a working download enough? The file exists; the user’s task is still incomplete.

That is where functional review differs from code review. I do not need to inspect every variable to discover that a user cannot complete a task. I need to open the feature, walk through it as a user, test less comfortable cases, and compare what happens with the original intent.

In another article, I explained why [AI Does Not Eliminate Engineering; It Forces Engineering to Become More Explicit](/articles/en/ai-does-not-eliminate-engineering/). Here that idea raises a concrete question: **what evidence justifies accepting what was implemented?**

## Review too late and alignment debt begins to accumulate

The problem grows when we accumulate several phases before reviewing them functionally.

An incomplete feature can leave open points that look small in isolation. The next feature starts building on decisions we had not yet fully validated. One screen depends on a partial workflow; a new module treats an earlier rule as settled; an integration hardens an interpretation we had not actually accepted.

The system keeps growing, and so does the distance between what exists and what we intended to build.

I call that distance **alignment debt**: new work built on an understanding that we had not yet validated deeply enough.

Technical debt usually refers to implementation decisions that make future change more expensive. Alignment debt can exist even alongside clean code, good tests, and a reasonable architecture. Its source is elsewhere: **we kept moving before confirming that the direction was correct**.

Agent speed can amplify it. The more layers we build on an unvalidated decision, the more work may be affected when we correct it.

## The checkpoint changes where autonomy belongs

My response was not to remove autonomy from the agent; doing that would throw away one of its greatest advantages.

It was to separate two things more clearly: **autonomy to implement** and **authority to accept**.

Inside a feature, the agent can research, plan, write code, run tests, fix errors, and try again. To accept it, however, I need enough evidence that it fulfills its purpose inside the product.

In practice, the cycle looks more like this:

1. Intent → acceptance criteria.
2. Agent implementation → tests and validators.
3. Functional review → findings (punch list).
4. Correction → revalidation → acceptance.

The important word is not “human” versus “AI”; it is **checkpoint**: a point of control that prevents progress without the necessary evidence.

Some checkpoints can be deterministic: tests, schemas, contracts, type checking, linting, security rules, and non-regression checks. Others still require judgment: architecture, user experience, product coherence, ambiguous situations, or side effects that are difficult to formalize.

OpenAI’s [practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) recommends combining autonomy with guardrails and human intervention, particularly when failure thresholds are exceeded or actions are sensitive. For more mature workflows, its evaluation guidance recommends examining traces, tool calls, handoffs, and end-to-end behavior rather than just the final output. ([OpenAI — Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals))

My experience matches that principle: **autonomy works better when the system knows where to stop and ask for evidence.**

## The human last mile does not mean coding by hand

For a long time, I thought supervising an agent meant reviewing the code it wrote. I now see the job differently.

My main intervention happens at the product level: open it, use it, compare results, and detect what is missing. When I find a gap, I do not need to say, “You programmed this function incorrectly.” I can describe what I observed and the expected behavior.

In the download example, the first finding would read like this; other findings might take similar forms:

- The download completes, but the document does not retain the annotation needed to locate the change. The expected result is for that information to remain available.

- When this condition occurs, the flow should continue this way.

- This information is still missing from the decision.

- This action exists, but it is not yet integrated with the rest of the process.

- These points must be closed before we move forward.

The agent can turn those findings into tasks, implement the corrections, and generate new tests. Then we return to the checkpoint: the test must now cover what was missing, and the walkthrough must confirm that the user can complete the task without losing behavior that already worked.

Human work is not necessarily writing the missing code. It is **recognizing that something is still missing**.

This matters particularly for domain experts. A person may not know every detail of a framework, yet still recognize an incomplete business rule or a workflow that violates the real operation. They can also detect when the product technically “works” in a way nobody would actually use.

## Acceptance needs evidence, not a final sentence

Changing the operational meaning of “done” begins with defining what evidence is needed to accept each type of work.

The greater the impact, the stronger the evidence should be. For example:

- **Local change:** a clear diff, a specific test, and no relevant regression.

- **Feature:** acceptance criteria, tests, and a functional walkthrough.

- **Integration:** interface, state, and failure validation across components.

- **Sensitive change:** deterministic controls, human review, and a rollback procedure.

- **Product feature:** correct behavior inside the complete user flow, not merely technical existence.

[NASA’s systems engineering guidance](https://www.nasa.gov/reference/system-engineering-handbook-appendix/) treats validation as a planned activity for demonstrating that a system satisfies user and stakeholder expectations. That logic is more useful to me than treating “done” as an internal label produced by the agent.

The agent may declare that its work is finished; **the engineering system decides whether the result is accepted**.

## Seven questions before moving to the next phase

Before I let one feature become the foundation for the next, I now try to answer seven questions:

1. **What was the user supposed to be able to do at the end?** Not which files had to change, but which capability had to exist.

2. **What evidence shows that the main case works?** Tests, validators, a demonstration, or some combination of them.

3. **What happens outside the happy path?** Errors, partial states, permissions, retries, and unexpected data.

4. **Is the feature integrated or does it merely exist?** Correct code can still sit outside the real workflow.

5. **Which assumptions did the agent make that we have not yet validated?** Especially around business logic, user experience, or architecture.

6. **Which findings remain open?** If the punch list contains a finding that prevents the intended outcome, the feature is not accepted even if the original plan is green.

7. **Would I confidently build the next layer on top of this?** If the answer is no, we are not done yet.

Not every task needs the same level of control. A small local change does not need the same process as payments, permissions, or clinical data. The underlying question remains the same: **what evidence justifies building the next layer on top of this one?**

## Speed needs checkpoints

I still find it impressive how much an agent can do without constant intervention. It can navigate a repository, understand relationships among files, build components, call tools, and correct itself over increasingly long periods.

I do not want to lose that capability; I want to use it without confusing movement with direction.

That is why I try to give agents autonomy inside clear boundaries and reserve acceptance for the points where the product itself needs to be checked. This connects with another question: [Do We Really Need Another AI Agent—or Should the System Know This Already?](/articles/en/do-we-really-need-another-agent/) The more decisions we can turn into rules, tests, and validators, the less quality depends on someone—human or agent—remembering to check them manually.

AI can travel most of the road, and it can travel it quickly; that is precisely why stopping in the right places matters.

In short, “done” is a declaration; **accepted is a conclusion backed by evidence**.

---

## References

- NASA, **Product Validation**: verification versus validation; requirements compliance versus user expectations and intended environment. https://www.nasa.gov/reference/5-4-product-validation/

- NASA Systems Engineering Handbook, **Verification and Validation Plan / Requirements Verification and Validation Matrices**. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

- GitHub Docs, **Review AI-generated code**: testing, static analysis, context, intent, and architecture. https://docs.github.com/en/copilot/tutorials/review-ai-generated-code

- OpenAI, **A practical guide to building agents**: guardrails, human intervention, and escalation criteria. https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/

- OpenAI API, **Evaluate agent workflows**: traces, graders, and end-to-end agent workflow evaluation. https://developers.openai.com/api/docs/guides/agent-evals
