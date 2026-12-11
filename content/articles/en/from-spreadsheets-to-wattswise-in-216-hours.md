# From Spreadsheets to WattsWise in 216 Hours: Where AI Helped—and Engineering Still Mattered

The story of WattsWise begins before any code was written. It begins with the calculations that recur in an electrical engineer’s day-to-day work: current, power, power factor. I could turn to Excel templates, downloaded from the internet or developed over the course of my career, but using them meant locating the file, opening it, and finding the right worksheet. Nor were they always connected. With experience, it was often quicker to enter the formula directly in Excel; at other times, opening the computer’s calculator was enough. I solved the immediate problem, although I did not always keep a record of the calculation that I could reuse later.

What began as that familiar engineering frustration became WattsWise, an interconnected set of electrical calculation tools—and an experiment in building software with AI while retaining technical ownership.

I logged **216 hours of active work** between the first concept sketch and submitting WattsWise version 1.0.0 to Google Play Console for its initial review. Those hours revealed something worth examining: which parts of product development could AI accelerate, and which decisions were still mine to make?

## The spreadsheet wasn't broken. The workflow was.

Spreadsheets remain indispensable engineering tools. A change to a load estimate can affect current, voltage drop, and power-factor considerations; if those steps live in separate files or calculators, the engineer becomes the integration layer. The calculated current, for instance, may become an input to the voltage-drop calculation.

I also tried online calculators. The test was practical: did their inputs fit the job? Fixed defaults and isolated forms could turn a quick calculation into another round of manual reconciliation. Rather than replacing every spreadsheet, the goal was to build a set of connected calculators that could carry data from one calculation into the next while leaving engineers free to adjust parameters as the job required.

**The tool had to adapt to the engineering problem, not the other way around.** Voltages, frequencies, and units needed to be adjustable to suit each calculation, while the engineer retained control over assumptions, design criteria, and applicable codes such as IEC or NEC.

The product idea was becoming clearer: **stop asking engineers to carry the same numbers from one isolated calculation to another**. The unfamiliar part was how to build the application without losing control of the engineering behind it.

## An AI-assisted workflow needs someone to own the answer

I approached development with domain knowledge rather than a conventional software team: the electrical relationships, expected behavior, and practical use cases were mine to define. AI helped translate those relationships and business rules into Flutter code and a functional interface, without building each component manually from scratch.

I organized the workflow around two complementary jobs. An **executor** produced implementations within defined constraints; an **auditor** reviewed the result and returned potential faults or deviations for correction. The value of that review also depended on shared assumptions: if they were wrong, both agents could arrive at the same wrong answer. Final acceptance remained mine.

Code can compile and answer the wrong question if its electrical assumptions are wrong. Designing the interaction between quantities meant deciding which to retain and which to recalculate. In the power module, when voltage changes and the phase configuration stays the same, [the rule chosen for WattsWise](/wiki/wattswise/decisions/calculation-architecture.html#d04-use-calculation-anchors-rather-than-an-unrestricted-circular-solver) retains apparent power and recalculates current. The equation relates those quantities; engineering judgment determines which one serves as the anchor. One screen could show the correct current while the next received the previous value.

The acceptance question must therefore extend beyond whether the code runs: **does the resulting behavior match the engineering problem the product promised to solve?** This need for verifiable criteria explains why [AI makes engineering more explicit](/articles/en/ai-does-not-eliminate-engineering/).

[Flutter’s unit, widget, and integration tests](https://docs.flutter.dev/testing/overview) let us examine that same problem from three perspectives: a unit test could check that apparent power stays constant and current is recalculated; a widget test, how the interface responds to a voltage change; and an integration test, whether the next module receives the updated current.

**Verifying a formula and verifying the path its result takes are complementary responsibilities.**

## The hidden bottleneck: passing intent from one step to the next

The more modules appeared, the more important it became to preserve a correction beyond the screen where it was found. Decisions about formulas, units, shared data, and the scope of each module had to survive new implementation tasks and new rounds of review. A shared number must retain its unit: passing a value without distinguishing W from kW does not preserve context. If every conversation began by reconstructing those decisions, some of the time saved through code generation would disappear into coordination; worse, a rule could change accidentally without anyone noticing.

The executor-auditor workflow helped identify errors, but an unresolved ambiguity could reappear in each review. Addressing it at the source made that lesson available to subsequent implementations.

The lasting lesson was to [prioritize better specifications over adding more agents](/articles/en/more-agents-or-better-specifications/): preserve explicit requirements, conventions, known constraints, acceptance criteria, and the outcomes of earlier reviews. That way, important decisions survive each handoff.

That relationship between knowledge and the capacity to execute also appears in the [2025 DORA report on AI-assisted software development](https://dora.dev/research/2025/dora-report/), which describes AI as an amplifier of an organization’s existing strengths and weaknesses.

A well-defined technical decision can be reused across successive implementations; an ambiguity can spread just as easily. **The greater the capacity for execution, the more important the quality of the knowledge guiding it becomes.**

## What the 216-hour figure measures—and what it doesn't

The stopwatch started with the first concept sketch and stopped when version 1.0.0 was submitted to Google Play Console for its first review. I counted active work on product definition, core logic, architecture, interface, and branding, not passive waiting time. The record gave Studios216 its name: a way to remember where the project began.

To put the effort involved in a project of this kind into perspective, consider a **hypothetical traditional development scenario: around 800 hours of work and a budget of USD 50,000**.

The 800 hours and budget are planning estimates; the 216 hours are a record of active work. An economic comparison between projects would also need to account for their scope, quality, rates, and team composition.

Three measures matter here: recorded work hours, outside capital, and total economic cost. Building that initial version without outside capital did not make the work free: my own time, equipment, services, maintenance, and learning all have economic value, along with the opportunity cost. Funding answers where resources come from; cost answers what they amount to in total.

Finally, the original milestone was *submission*, not instant distribution. [Google Play's publishing guidance](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en) distinguishes review from public availability.

## What remained after the first release

WattsWise turned that initial need into an electrical calculation app whose connected tools share information, allowing related tasks to be approached without starting the whole process again.

The product continued to evolve after its first submission. Today it brings together power calculations, voltage drop, fault-current estimates, conductor references, and additional diagnostics, which can be explored in the [WattsWise listing on Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise).

The more consequential result was a change in how I approached technical projects. With AI, an engineer who understands a domain can move from problem definition to a working first implementation in ways that were previously harder to attempt alone. Domain knowledge helps define which mathematical relationships, data, and behaviors the software must preserve; generating code is only part of owning a product. Decisions about assumptions, interfaces, validation, maintenance, and release readiness still need a responsible author. When [turning an idea into a functional product](/articles/en/from-idea-to-functional-product/), the need to decide **what to build, what to verify, what to correct, and when to accept the result** remains.

I started by wanting to stop repeating spreadsheet work. I ended up with a change in method: turn recurring technical knowledge into a reusable system, use AI to accelerate implementation, and retain engineering responsibility. **The 216 hours tell you how long the first milestone took; the engineering choices explain what made those hours useful.**