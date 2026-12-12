# From an Idea to a Functional Product: What I Have Learned Building Software with AI

A few years ago, many software ideas could spend months trapped between a notebook and a spreadsheet. They often sat behind a vague promise to build them someday. Today, if you work with AI, your idea can travel that distance much faster. Models reason about code, agents use tools, and development environments connect more stages of the work.

In my own projects, that speed has taught me something: **seeing an application appear quickly does not mean you already have a product**. The difference becomes apparent when someone starts depending on it.

AI can help me explore an architecture, propose a data model, write an API, or build an interface. It can also generate tests, inspect errors, and document decisions. But producing more code does not remove judgment: it shifts my attention toward correct behavior and the evidence required to accept the result.

## A working demo can still be far from ready

There is something compelling about watching an application appear in minutes. You write an instruction, and the model generates components, connects a database, and creates a few routes. Suddenly there is something you can open in a browser. If the interface also looks polished, the sense of progress is enormous. And it is progress; there is no reason to dismiss it.

A prototype can validate a hypothesis, make a workflow visible, or support a conversation that previously existed only in the abstract. A minimum viable product (MVP) may also be exactly what an early stage requires. The problem begins when we confuse **being able to demonstrate something** with **being ready to put it in front of real users and be accountable for its behavior**.

Imagine an application for storing private projects. In the demo, creating a project and opening it again seems sufficient.

With two different accounts, another question arises: can one person access another person’s project? If the connection fails while a change is being saved, does the project remain in a consistent state or is information lost?

Operating for real users requires different guarantees: consistent data, permissions that actually constrain access, and states that do not contradict one another. We also need a repeatable deployment path, recovery mechanisms, and enough observability to reconstruct what happened. Tests, security, and traceability help us check those conditions.

The gap is not simply a matter of adding more features. It is the move from **showing that something can work** to **demonstrating that it can work under real conditions**.

That is why an “I built a complete SaaS with AI in an afternoon” video can be impressive while showing only part of the journey. In [the story of WattsWise](/articles/en/from-spreadsheets-to-wattswise-in-216-hours/), I recorded 216 hours of active work from the first concept sketch to the submission of version 1.0.0 to Google Play Console for its first review. The record has a clear boundary: it measures neither time to public release nor the entire life of the product.

## AI changes the distribution of effort; it does not remove the development lifecycle

The [DORA 2025 research on AI-assisted software development](https://dora.dev/research/2025/dora-report/) describes AI as an **amplifier**: it magnifies strengths and weaknesses in the working system already in place. The tool does not repair a weak development process by itself, yet treating it as autocomplete misses the change. DORA suggests that the effect depends on the system surrounding AI, not that AI improves every project.

As implementation accelerates, the distribution of effort changes. Producing an initial version may become cheaper; defining correct behavior, preserving context, reviewing decisions, and verifying outcomes can become proportionally more important. Code generation does not make those activities disappear: **it moves them closer to the center of the work**.

I no longer think about the path as simply “idea → code.” A more useful sequence includes what happens before and after implementation:

1. Idea → problem → criteria.
2. Architecture → implementation.
3. Tests → audit → correction.
4. Deployment → observation → feedback → improvement.

AI can participate in almost every stage; what matters is that **not every stage depends on the same kind of reasoning or the same source of truth**. Exploring an architecture calls for technical judgment; checking a defined permission calls for a reproducible test. Real use, in turn, may reveal needs the initial specification did not anticipate.

## More speed requires stronger ways to inspect and reverse change

The faster an agent can modify a system, the more important it becomes to know what changed, compare states, reproduce results, and return to an earlier version when necessary.

Git, isolated environments, containers, automated tests, continuous integration, and change review become no less relevant when agents enter the workflow; they give those agents a safer surface on which to operate.

Rolling back code, however, does not automatically restore data. If a change transforms it, recovery needs its own procedure and tests.

GitHub’s guide to [reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) recommends beginning with automated tests and static analysis, then checking whether the change actually fits the project’s purpose, requirements, and architecture. Code can compile and pass existing tests while still solving the wrong problem.

A practical rule follows: **the higher the generation speed, the stronger the inspection and rollback capability should be**. Any tool capable of producing many changes quickly can scale a poor decision just as quickly; AI is no exception.

## As a project grows, preserving intent becomes part of the architecture

In a small project, many decisions can live in your head: why a certain structure was chosen, which part should remain untouched, or when a rule allows an exception. With agents, that model stops scaling very quickly.

A model does not share our decision history or know which conversation contains a critical constraint. If the project depends on that knowledge, it has to become retrievable: specifications, examples, contracts, documentation, tests, rules, decision records, or useful memory.

This connects directly with [AI Does Not Eliminate Engineering; It Forces Engineering to Become More Explicit](/articles/en/ai-does-not-eliminate-engineering/): as we delegate more execution, decisions that could once remain implicit have to become observable criteria.

A specification stops being a document written at the beginning and forgotten: it becomes an interface between intent and execution. In the private-project application, “only the owner can access their projects” would be a requirement; the results of a test with two accounts would be evidence. The reason for that rule should be available to whoever modifies the system later.

Memory changes function as well: I do not need a system to remember “everything,” only the information that could alter a future decision.

Too many instructions, stale documentation, or irrelevant memory can make the work as difficult as insufficient context. The useful criterion is not how much we can store, but **which information deserves to remain active and why**.

## Security and quality have to enter before the application “works”

I also stopped treating security, quality, and maintainability as a final inspection that begins after the interface already responds. [NIST’s Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) argues for the opposite. Secure development practices should be integrated throughout the lifecycle rather than attached at the end as a patch.

If a feature can appear in minutes, finding a broken permissions model, an exposed route, or an architectural decision that makes a critical flow almost impossible to test may be more costly when discovered late.

In our earlier example, checking that the owner can open their project would not be enough: we would also need to demonstrate that another account cannot access it, even through a direct API request. Hiding a button is not the same as preventing access.

I prefer controls to enter while the system is being built: tests for objectively verifiable behavior, automated validation for clear rules, focused review for high-risk changes, and human approval when impact or uncertainty justifies it.

AI can help create and execute many of those controls; **it should not be the only authority deciding whether its own result is acceptable**.

## Orchestration means coordinating decisions, not accumulating agents

The word “orchestration” is often associated with several agents working in parallel. To me, it means deciding **what work should happen, in what order, with what context, through which tool, under which constraints, and with what evidence at the end**.

Sometimes that will require multiple agents; in other cases one agent, good tools, and deterministic software are enough. In [Do We Really Need Another AI Agent—or Should the System Know This Already?](/articles/en/do-we-really-need-another-agent/) I explored that boundary directly: if a decision is stable, repeatable, and objectively verifiable, it may belong in the system instead of being reasoned through again on every run.

OpenAI’s [practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) points in a compatible direction: start with strong foundations, provide clear tools and instructions, and use guardrails. It also preserves a role for human intervention, especially around repeated failures or high-risk actions.

**Orchestration is not about maximizing autonomy; it is about assigning autonomy where it creates value and constraints where they reduce risk**.

## AI can audit too; acceptance still needs an external reference

The same AI that implements can contribute to review by proposing tests, searching for inconsistencies, comparing files, analyzing logs, or suggesting scenarios we had not considered. A second model or a separate agent can also bring another perspective and reduce dependence on a single context.

If acceptance means only that the agent reports completion, even another agent cannot solve the problem: the definition remains circular. We need something outside that declaration against which to compare the result: a test, contract, requirement, simulation, known data, human review, or a combination of those forms of evidence.

In engineering, asking the contractor whether the work was finished was not enough. There were drawings, specifications, tests, punch lists, and closure criteria. AI-assisted development deserves the same discipline, even when many of those activities can now happen much faster.

This is why I find it useful to separate two verbs: **generate** and **accept**. AI can generate a great deal; acceptance still means demonstrating that the result satisfies what matters.

## The skill gaining importance is directing the working system

The most interesting shift is not that I can request code without writing every line. It is that a growing share of the work moves toward higher-level decisions.

We have to know when to explore and when to consolidate. If an implementation does not meet expectations, does it need another iteration or is the problem poorly defined? The right move may be changing the model, changing the tool, or correcting something more basic: the specification.

Above all, someone still has to decide what evidence is sufficient to move forward.

Technical judgment takes on another dimension: it combines architecture, requirements, domain knowledge, tool use, evaluation, quality assurance (QA), and security. It includes the ability to stop the process when something “works” but is not yet good enough.

It is not simply prompting; **it is AI-assisted technical direction**.

## Before calling what we built a product, I would use seven questions

No universal checklist can declare every piece of software ready. Still, these seven questions help me distinguish a promising demonstration from something beginning to behave like a product:

1. **Does it solve the right problem?** A function operating correctly does not mean it addresses the real need.

2. **Is the important behavior specified?** Especially permissions, states, errors, limits, and exceptions.

3. **Can I demonstrate that critical behavior works?** Not only through a conversation, but through tests, data, contracts, or observable evidence.

4. **Do I know what changed, and can I go back?** Versioning, traceability, and rollback become essential as speed increases.

5. **What happens when something fails?** A system is also defined by how it maintains limited service, recovers, and communicates errors. If the connection drops, for instance, it should not report a save that the server has not confirmed.

6. **What requires human review?** Some decisions can be automated; others need explicit approval because of impact or uncertainty.

7. **What will we know after deployment?** Logs, metrics, user feedback, and observability turn real usage into information for the next iteration. In our private-project example, rejected access attempts and save errors can guide that review without logging users’ private data.

If I cannot answer several of these questions, I may still have something valuable. I simply would not consider it ready to carry the responsibilities of a product.

## The distance from the idea is shorter; direction matters more

AI has reduced the cost of translating intent into an initial implementation. That creates possibilities for people who understand a problem deeply even if they have not spent their careers writing code. Lowering that barrier does not remove the others; it changes their relative importance.

I am no longer impressed only by how quickly AI can build something. I am more interested in a harder question: **can that system remain understandable, verifiable, and maintainable when it stops being a demo and starts having real consequences?**

That is the important transition. AI shortens the path from idea to first version. **Engineering, orchestration, and validation decide whether that speed can become something other people can trust and we can sustain**.

---

## References

- [DORA — *State of AI-assisted Software Development 2025*](https://dora.dev/research/2025/dora-report/): AI as an amplifier of strengths and weaknesses in the surrounding working system.
- [GitHub Docs — *Review AI-generated code*](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code): automated testing, static analysis, and review of context, requirements, and architecture.
- [NIST — *Secure Software Development Framework (SSDF) Version 1.1*](https://csrc.nist.gov/pubs/sp/800/218/final): secure software practices integrated into the development lifecycle.
- [OpenAI — *A practical guide to building agents*](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/): tools, guardrails, architectural simplicity, and human intervention.
