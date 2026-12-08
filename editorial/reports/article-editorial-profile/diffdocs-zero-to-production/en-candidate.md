# DiffDocs in 3.5 Months: What AI Accelerated—and What Still Required Engineering

I did not set out to start a software company. I wanted to solve a problem I knew firsthand: comparing documents manually. Two Word files open side by side, pages to scroll through, and, in Excel, rows to check one by one. A different date in a contract, a changed figure in a specification or a moved row can alter how a document is understood. Finding the difference is only half the work; understanding what it means is the other half. That was the starting point for DiffDocs.

From that need to a functioning SaaS, **3.5 months** elapsed. Project records put incremental external cash outlay at roughly **USD 140** during the sprint. One figure measures delivery time; the other, additional cash spent. That cash figure excludes the value of my professional time, existing hardware, electricity, connectivity and accumulated expertise. Total economic cost is a different question, one I will return to later.

Before attributing that timeline to AI, consider two apparently contradictory findings. In a controlled [Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/) experiment, one specific programming task was completed 55.8% faster with GitHub Copilot. A [METR randomized trial with experienced developers](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf) found that completion time increased by 19% when AI tools were allowed in mature repositories. In 2026, METR explained why its newer sample could not provide a clean estimate either: many developers would not participate if they had to work without AI.

A bounded task and a mature repository pose different problems. DiffDocs does not demonstrate that anyone can become ten times more productive. The interesting question is which work could be compressed when domain knowledge, architecture, testing and decisions remained under clear ownership.

## From comparing files to building a SaaS

Manual comparison asks us to answer two questions at once: **what changed, and what does that change mean?** A list of differences might answer the first while leaving the second untouched. My aim was to reduce that noise and return differences that could be reviewed in context. The public product described in this case supports [DOCX, PDF, XLSX, and CSV](https://diffdocs.studios216.com/), with a consistent visual language for added, modified, deleted and moved content.

A comparison engine was necessary, but it was not enough. A user needed to sign in, submit files, receive results and manage credits; the application needed tenant isolation, background processing, job queues, temporary storage, billing, webhooks and transactional email. Security, observability, testing and deployment were also part of the work. Comparison was the heart of the product; the operating SaaS was the system that had to support it.

## The pieces that made the product possible

The scope took shape across seven related areas:

- **document ingestion and comparison:** DOCX, PDF, XLSX, and CSV; extraction, normalization, and change detection.
- **asynchronous processing:** background jobs, with differentiated queues for normal and heavy workloads.
- **reactive frontend:** uploads, job tracking, and rendered results.
- **multi-tenancy and access:** users, organizations, permissions, and data isolation.
- **billing:** credits, checkout, webhooks, and reconciliation.
- **security and QA:** static and dynamic analysis, secret scanning, upload antimalware, container hardening, smoke tests, and release gates.
- **operations:** analytics, SEO, observability, and reproducible deployment.

One example shows why all those areas matter. Successful login establishes that the system recognizes a user; it does not establish that the user can access only their own resources. The [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/general-design-principles.html) treats tenant isolation, tenant-aware identity, instrumentation and repeatable onboarding as structural SaaS concerns.

## What happens between upload and results

On the screen, the sequence looks short: upload, extraction and normalization, diff engine, results. Making those four steps work involves validating file type and size, scanning uploads, preparing text, tables and structure, routing heavy workloads, preserving history and rendering an understandable result. Part of the simplicity for the user comes from handling those responsibilities behind the screen.

Return to the date, the figure and the moved row from the beginning. In DiffDocs, green indicates added content, yellow modified content, red deleted content and blue moved content. Each color helps identify a change without reconstructing it from two documents. Deciding what the change means remains the reader's job.

## How the 3.5 months were spent

The phases did not unfold in a perfectly ordered sequence. As the comparison engine matured, the interface, queues, billing and security controls evolved too. To trace the work, it is more useful to distinguish seven blocks than to draw an artificial timeline:

1. **Base architecture:** authentication, data schema, Docker Compose, and API structure.
2. **Diff engine:** parsers, normalization, comparison logic, and rendering.
3. **Frontend:** React/Vite, file uploads, and job tracking.
4. **Workers and queues:** Celery, Redis, and separation between normal and heavy workloads.
5. **Billing:** Lemon Squeezy integration, webhooks, credits, and reconciliation.
6. **Hardening and QA:** security, smoke tests, SEO, analytics, and release gates.
7. **Production:** final configuration, validation, and go-live.

Two decisions illustrate the dependencies between these blocks. A heavy XLSX should not compete on the same terms as a lightweight comparison; [Celery task routing](https://docs.celeryq.dev/en/main/userguide/routing.html) allows different workloads to be directed to different queues. And a visible checkout was only the beginning of billing: [Lemon Squeezy recommends validating webhook signatures](https://docs.lemonsqueezy.com/help/webhooks/signing-requests), returning reliable responses and designing recoverable event processing.

## Time and cost tell different stories

How can we put the economics of this experience into perspective without turning it into a promise of savings? Rather than invent an agency quote or appeal to a universal market benchmark, we can define a staffing scenario and make its assumptions explicit.

In May 2025, the U.S. [Bureau of Labor Statistics](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) reported median annual wages of USD 135,980 for software developers and USD 104,300 for software QA analysts and testers. For **two developers and one QA role over eight months**, the arithmetic is straightforward: (2 × 135,980 + 104,300) × 8/12 = **USD 250,840** in direct salary-equivalent cost. Product management, UX, DevOps, benefits, overhead, recruiting and vendor margin are excluded.

This scenario puts one possible distribution of responsibilities into perspective. It neither estimates what an agency would charge for DiffDocs nor establishes that such a team would necessarily take eight months. The useful comparison is that the project concentrated under one technical owner responsibilities commonly distributed across several roles in another operating model.

Subtracting USD 140 from USD 250,840 and calling the result savings would therefore be misleading. The first figure is actual incremental external cash; the second is a salary-equivalent scenario. The professional time, equipment and prior experience that made the work possible also have economic value.

## The way work was coordinated changed

Traditional teams offer specialization, peer review, organizational continuity and parallel work. The trade-off is that a product decision may cross several boundaries: design, backend, frontend, QA and DevOps. Each handoff carries context to communicate, questions to resolve and agreements to keep aligned.

DiffDocs reduced many of those handoffs. I kept architecture and acceptance criteria under one technical responsibility; different models and tools acted as implementers, reviewers or accelerators. Coordination changed shape: some of the exchanges between people became specifications, instructions, tests and evidence.

That also changes where an error can appear. An ambiguous specification can become ambiguous code very quickly; a wrong data model can spread across many files; a shallow test can approve the very behavior that needed correction. Speed contributes value when the loop connects specification, implementation, validation and evidence.

## The tools changed; the purpose remained

Early work relied mainly on Codex inside the editor, copy-paste and manual execution. Then came Skills and MCP, followed by CLINE/ROO, code indexing with local embeddings and a multi-model strategy. The workflow evolved alongside the product, rather than being fully optimized before the work began.

Viewing that evolution as a list of tools obscures the more transferable lesson. These were the capabilities that changed the work:

- **repository context:** understanding files and relationships without re-explaining the project every turn.
- **tool use:** reading, editing, executing, and validating inside a controlled workflow.
- **specialization:** choosing different models when different tasks benefited from different capabilities.
- **continuity:** having alternatives when token limits, latency, or availability appeared.
- **auditability:** refusing to treat “done” as sufficient evidence.

That helps explain the contrast between the studies at the beginning: a speedup on a specific task does not necessarily contradict a slowdown in a mature repository. **AI does not supply a fixed productivity multiplier.** Its effect depends on task type, context, expertise and how the work is organized.

## Security from day one: from controls to evidence

During the project, the project used the label 'Tier 3' internally to identify an advanced set of controls and release gates. It was a working classification, not a certification or an official level from NIST, OWASP or any third party.

The practical question was which controls could be verified before a release. [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) recommends integrating security into the development life cycle; [OWASP ASVS](https://owasp.org/projects/asvs) provides a basis for verifying technical application-security controls. In that spirit, DiffDocs incorporated secret scanning, SAST/DAST, upload antimalware, security headers, container hardening, SBOM generation and automated release gates.

Preventing exposure and knowing which components a release contains are different jobs. [GitHub Push Protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) aims to block secrets before they enter repository history; CISA's 2025 guidance on [minimum SBOM elements](https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf) emphasizes associating an inventory with each software version or update. No control guarantees the absence of vulnerabilities. Together, these measures help reduce blind spots and provide evidence for release decisions.

## Executing a decision and making it are different jobs

AI was particularly useful for extensive tasks with verifiable results: scaffolding, refactors, test generation, codebase search and documentation, as well as configuration, exploring alternatives and repetitive execution. It also made it easier to move between implementation and audit without assembling a separate team for each transition.

Consider the moved row from the opening again. What should the engine recognize as a move rather than a deletion followed by an addition? The answer affects the result the user sees. The same is true of decisions about tenant isolation, potentially malicious files, heavy-queue thresholds and release-blocking conditions. These are product, architecture and risk decisions.

This is the distinction I find most useful in the experience: **AI reduced the cost of executing decisions while increasing the value of formulating them clearly and verifying them rigorously.**

## A real product and the limits of the case

DiffDocs moved beyond a private experiment. In the public version described in October 2026, the browser-accessible product offered DOCX, PDF, XLSX and CSV comparison, visual results and privacy by design. Explore the product at [DiffDocs](https://diffdocs.studios216.com/).

A functioning SaaS does not make this workflow a universal recipe. A regulated application, a strict availability contract, extremely sensitive data or a large organization may require more people, separation of duties and independent review. The experience expands what one technically accountable person can build without replacing the value of specialization.

## Five lessons I took from the project

**1. Context is as valuable as model quality.** If every task begins by reconstructing repository relationships, some of the time saved generating code is lost, and the risk of duplicating logic or forgetting decisions increases.

**2. Speed without gates is not productivity.** A quick change becomes progress only when it builds, passes tests, respects security and preserves the product contract. The distinction between completing a plan and accepting a working feature is also the subject of [AI Said “Done”. The Product Had a Different Opinion](/articles/en/ai-said-done/).

**3. Tools change; contracts survive.** Editors, models and providers can rotate without losing specifications, tests, observability or acceptance criteria.

**4. Provider alternatives alone do not create continuity.** A backup has operational value when work and its context can move, not when it merely increases the number of available models.

**5. Human architecture remains the right bottleneck.** When producing code costs less, deciding what to build, how to verify it and when not to deploy deserves more attention.

## Conclusion: keeping responsibility in view

DiffDocs does not prove that six people are unnecessary or that USD 140 replaces months of professional work. It shows how domain expertise, explicit architecture, AI agents, automation and verifiable gates concentrated work that another operating model would have distributed across a larger structure.

The project began with a question about documents: what changed, and what does that change mean? Building the software raised a similar question about generated code: what has changed, and how do we know the result still fulfills its purpose? **Who keeps the mental model, the criteria and the accountability when code becomes cheap to produce?** For me, DiffDocs was one practical answer. More than the 3.5-month headline, that is the lesson worth carrying into the next project.
