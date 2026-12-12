# AI Does Not Eliminate Engineering; It Forces Engineering to Become More Explicit

If you build software with AI, you probably recognize one of its most attractive promises: **“tell it what you want, and it will build it.”**

To a point, it’s true. An agent can read your repository, propose an approach, write code and run tests in a short time.

The problem comes next: **producing a result is not the same as demonstrating that the result is acceptable**.

Engineers already know that distance well. An electrical installation is not accepted because the contractor says, “finished”; a system is not released because it looks complete; critical equipment does not enter service because someone says it works. We compare the result with drawings, specifications, acceptance criteria, tests, observations, and evidence.

AI does not remove that logic; it makes it more important. If we can get a first version sooner, we need to know in advance **what it means for that version to be correct**.

## A first delivery is not technical acceptance

This was one of the first lessons I carried from traditional engineering into AI-assisted software work.

In an industrial project, a vendor can deliver a panel, calculation report, drawing, or equipment package that looks perfectly reasonable and still contains a deviation. That is why technical review exists: the deliverable is compared with what was actually required.

AI-generated software deserves the same distinction: the code may compile, existing tests may pass, and the interface may look right. Even if the agent reports that its entire plan is complete, we may still have the wrong problem solved beautifully.

Imagine asking an agent to add a date filter to a report. If the tests only check that it returns a list, they could pass even when that list contains records outside the requested range. The code works in the most basic sense, but it misses the purpose of the filter.

[GitHub](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) makes this explicit in its own guidance for reviewing AI-generated code: automated tests and static analysis come first; reviewers should then check whether the change matches the project’s purpose, requirements, architecture, and design patterns. The question is not only whether the code runs, but whether it solves the right problem under the right constraints. In our report example, that means checking which records come back, not just whether anything comes back.

That gives me a useful distinction: **generation produces a proposal; acceptance demonstrates that the proposal meets a criterion**. The second part is still engineering.

## AI moves the bottleneck toward definition

When writing code absorbed much of the effort, it made sense to focus on implementation. Agents are changing that relationship.

If an agent can produce in minutes what once took hours, “How do I implement this?” is no longer the only important question. What problem are we solving, and which behavior must remain unchanged? We need to identify the risks, constraints, acceptable deviations and evidence that will let us accept the change.

In other words, **AI can make execution cheaper while making ambiguity more expensive**.

A vague instruction can quickly become a large amount of code, a wide diff and an even larger review problem. When the objective is clear, that same speed helps us move forward; when it isn’t, it can accelerate rework, too.

The [2025 DORA report](https://dora.dev/research/2025/dora-report/) on AI-assisted software development reaches a similar idea from an organizational perspective: it describes AI primarily as an **amplifier** of the strengths and weaknesses already present in a team and its system.

[Google Cloud’s summary](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) reports that 90% of surveyed technology professionals use AI at work; more than 80% report productivity gains; at the same time, 30% report little or no trust in AI-generated code.

Those are survey results, not a universal measure of productivity. Taken together, they reveal an important distinction: **using more AI and trusting it blindly are not the same thing**.

## When the specification becomes part of the system

In engineering, a useful specification doesn’t exist to fill pages. It reduces incompatible interpretations.

[NASA’s *Systems Engineering Handbook*](https://www.nasa.gov/reference/system-engineering-handbook-appendix/), for example, includes guidance on writing requirements and on defining how those requirements will later be verified; its verification matrix connects each requirement with the method used to demonstrate compliance.

That idea becomes especially useful when agents are doing more of the implementation. It is not enough to say:

> Implement this feature.

The system becomes much easier to direct when it also knows:

- The objective and scope: what must change and what is out of scope.
- Constraints and interfaces that must not break.
- Acceptance criteria and expected tests.
- Risks that require review.

Not every task needs a fifty-page specification.

Return to the report filter: the requirement could say that both start and end dates are inclusive. To check those boundaries, we could prepare records on both dates, immediately before and immediately after, and compare the results with what we expect. We would also need to check that the report still behaves as before without a filter.

The detail we need depends on what is at stake: changing a label does not require the same controls as changing a calculation. The more autonomous the agent becomes, the less I want important decisions to depend on guesses.

That is why I see a specification as more than the instruction that starts the work: an **interface between intent and execution**. It guides implementation, informs tests and gives the audit a stable reference point.

## My workflow looks more like a punch list than a prompt

The analogy that has helped me most comes from inspection and quality control.

When an industrial project is approaching completion, the review is not a conversation about whether the contractor feels confident: we inspect the deliverable, and deviations become specific findings. Those findings enter a punch list. Each one is corrected, checked again and closed if the evidence supports closure.

My AI workflow gradually started to look much more like that:

1. plan
2. implement with AI
3. audit
4. turn deviations into findings
5. correct
6. verify again
7. accept

The value is that every stage leaves evidence. Planning makes the expected result explicit; implementation then produces the change that audit compares with intent. Findings turn “something feels wrong” into verifiable issues.

If a record appears outside the range, the finding should identify the data, the filter applied and the difference between expected and observed behavior. Instead of asking someone to “fix the filter,” we have an observation we can reproduce. After correcting it, we repeat that test and the relevant regression checks.

Another model can help review the work without solving governance by itself: one model can implement and another can audit. We can use evaluation-and-refinement loops such as [Anthropic’s *evaluator-optimizer* pattern](https://www.anthropic.com/engineering/building-effective-agents), where an output is evaluated against clear criteria and refined. Review adds another perspective; acceptance requires deciding what those criteria are and when the evidence is sufficient.

This difference between completing a task and accepting a product is also central to [AI Said “Done”. The Product Had a Different Opinion](/articles/en/ai-said-done/).

## Technical authority does not disappear; it moves

This is the shift I find most important: if AI writes a growing share of the code, human value does not disappear; it moves.

We used to spend much of our effort producing each line, calculation, document or procedure. Now we can delegate more execution and devote attention to another responsibility: **define, constrain, verify and accept**.

Someone still has to decide what should be built, what level of risk is acceptable, which architecture should be preserved, which information is trustworthy, which exception needs judgment, and which result can move into production.

[NIST](https://airc.nist.gov/) uses **TEVV—testing, evaluation, verification, and validation—** as a central part of its approach to managing AI risk. The lesson isn’t to distrust every generative output. When a claim or behavior can be checked, design the check rather than relying on the answer alone.

This connects directly with a question I explored later in [Do We Really Need Another AI Agent—or Should the System Know This Already?](/articles/en/do-we-really-need-another-agent/). Once a decision becomes stable, repeatable, and objectively verifiable, some of that knowledge can move out of conversations and into rules, tests, and deterministic software.

AI can help us get there. As long as its conditions remain valid, a verifiable rule need not be debated on every run. Technical acceptance needs a reference point outside the model’s own answer.

## Engineering becomes more explicit because implicit knowledge scales poorly

When you work alone, many decisions can live comfortably in your head: you know which part of the system you do not want to touch, why a rule exists and when it allows an exception. You may recognize a solution that “works” while violating the architecture.

An agent does not automatically share that history. If the decision matters, it needs to leave your head and become context, a rule, a test, a contract, an example or an acceptance criterion. A requirement explains what must happen; an architectural decision record can explain why one solution was chosen over another.

That can feel like additional work at first, but it creates something valuable: **knowledge stops depending exclusively on one person’s memory or one conversation**.

That is also why my approach to [working better with AI](/articles/en/working-with-ai/) has moved away from the search for the “perfect prompt.” As the task becomes more complex, finding one brilliant sentence matters less. Providing enough context and controls to move forward without losing intent matters more.

A specification does not eliminate judgment; it makes judgment visible. A test does not eliminate creativity; it defines what we do not want to break. An audit does not necessarily slow AI down; it prevents us from confusing speed with closure.

## So what should become explicit?

There is no universal template. Before delegating an important task to an agent, I try to answer these five questions:

- **What result do we want?** Not only which file should change, but which behavior should exist afterward.
- **Which constraints matter?** Architecture, security, data, compatibility, scope, cost, or any other real boundary.
- **How will we know it complies?** Tests, observable criteria, comparisons, validators, or human review.
- **What evidence should remain?** Logs, tests, diffs, reports, artifacts, or another trail that makes the work auditable.
- **Who accepts the result?** An agent can declare its task complete; that does not mean the system should declare the result accepted.

The difference seems small, but it changes our conversation with AI. We’re no longer just asking **“Can you do this?”**; we’re defining **“This is what doing it well means.”**

## Speed does not remove responsibility

AI can greatly shorten the time between an idea and a first implementation. I see no reason to give up that advantage.

But the faster execution becomes, the more expensive an ambiguous objective can become. That is why I do not see engineering and AI as competing forces, but as a redistribution of work. The machine can take on more production, exploration, and repetition; the human can spend more attention on intent, architecture, risk, evidence, and acceptance.

**AI does not eliminate engineering; it makes visible the engineering decisions that once remained implicit: more explicit, more traceable, more verifiable.**

For me, that is one of the most interesting changes in AI-assisted work: we do not stop thinking like engineers; we have to express much more clearly what it means for something to be truly well built.

---

## References

- DORA, **State of AI-assisted Software Development 2025**: https://dora.dev/research/2025/dora-report/
- Google Cloud, **Announcing the 2025 DORA Report: State of AI-Assisted Software Development**: https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- GitHub Docs, **Review AI-generated code**: https://docs.github.com/en/copilot/tutorials/review-ai-generated-code
- NASA, **Systems Engineering Handbook — Requirements Verification Matrix and Validation Plan**: https://www.nasa.gov/reference/system-engineering-handbook-appendix/
- NIST, **AI Risk Management Framework / AI Resource Center**: https://airc.nist.gov/
- Anthropic, **Building Effective AI Agents — evaluator-optimizer workflow**: https://www.anthropic.com/engineering/building-effective-agents