# DiffDocs in 3.5 Months: What AI Accelerated—and What Still Required Engineering

The problem is familiar: if AI made every developer faster on every project, the debate would already be over. It is not. A controlled [Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/) experiment reported a striking result: with GitHub Copilot, one specific programming task finished 55.8% faster. A [METR randomized trial with experienced developers](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf) found the opposite in mature repositories: when AI tools were allowed, completion time increased by 19%. In 2026, METR noted a limitation: many developers would not participate if they had to work without AI. The newer sample prevented a clean estimate of the current effect.

That tension is exactly what makes DiffDocs interesting. Rather than ask how much AI speeds things up, consider **what it accelerates, and under which conditions**. When domain knowledge, architecture, testing, and decisions remain under clear ownership, AI can compress work that previously required more coordination, more hands, or more calendar time.

DiffDocs moved from a concrete need to a functioning SaaS in **3.5 months**. Project records put external cash outlay during its development at roughly **USD 140**. The first measures time; the second, external cash outlay.

## The problem was not writing code

Manual document comparison sounds simple until the work matters. Picture two versions of a contract, engineering specification, spreadsheet, or report. A date changes, a figure no longer matches, a clause disappears, a row moves. A date can affect a deadline; a figure, a budget. Small changes, potentially large consequences.

Manual review forces a person to hold two contexts at once: **what changed and what that change means**. In every case, the format changes, but the cognitive burden remains. DiffDocs therefore began with a more specific goal than “build a diff”: reduce comparison noise and return differences that remain understandable in context. The current public product supports [DOCX, PDF, XLSX, and CSV](https://diffdocs.studios216.com/), using a consistent visual language for added, modified, deleted, and moved content.

The visible product was only part of the work. Receiving a file is not the same as completing its comparison: the service needed temporary storage, background processing, and transactional email, as well as access control and billing. To keep it running, it also needed security, observability, testing, and deployment. That is where the difference between a script that runs and a SaaS that operates begins.

## What was actually built

The diff engine was the core. Around it, I built the capabilities needed to compare documents, deliver results, and keep the service running:

- **document ingestion and comparison:** DOCX, PDF, XLSX, and CSV; extraction, normalization, and change detection.
- **asynchronous processing:** background jobs, with differentiated queues for normal and heavy workloads.
- **reactive frontend:** uploads, job tracking, and rendered results; the user can follow progress while processing runs in the background.
- **multi-tenancy and access:** users, organizations, permissions, and data isolation.
- **billing:** credits, checkout, webhooks, and reconciliation.
- **security and QA:** static and dynamic analysis, secret scanning, upload antimalware, container hardening, smoke tests, and release gates.
- **operations:** analytics, SEO, observability, and reproducible deployment.

Consider two organizations: they can share a platform, but their documents must remain separate. The [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/general-design-principles.html) treats tenant isolation, tenant-aware identity, instrumentation, and repeatable onboarding as structural concerns. In plain terms: **knowing who signed in is not enough; the system must control what they can access**.

## What does “3.5 months” actually measure?

The 3.5 months cover overlapping stages. While the comparison engine matured, the interface, queues, billing, and security controls evolved too. Seven blocks help trace that progress:

1. **Base architecture:** authentication, data schema, Docker Compose, and API structure.
2. **Diff engine:** parsers, normalization, comparison logic, and rendering.
3. **Frontend:** React/Vite, file uploads, and job tracking.
4. **Workers and queues:** Celery, Redis, and separation between normal and heavy workloads.
5. **Billing:** Lemon Squeezy integration, webhooks, credits, and reconciliation.
6. **Hardening and QA:** security, smoke tests, SEO, analytics, and release gates.
7. **Production:** final configuration, validation, and go-live.

Separate queues aim to keep heavy workloads from delaying lighter ones. [Celery’s task routing](https://docs.celeryq.dev/en/main/userguide/routing.html) directs different kinds of work to different queues: in DiffDocs, a heavy XLSX should not compete exactly like a lightweight comparison.

Billing did not end at “show a checkout”, either. [Lemon Squeezy’s webhook signature verification](https://docs.lemonsqueezy.com/help/webhooks/signing-requests) helps establish where an event came from; reliable responses and recoverable processing also matter. If event delivery fails, the payment itself has not necessarily failed.

## What does the economic comparison actually show?

Put those 3.5 months in perspective with a hypothetical scenario: a team with distributed responsibilities. Keep salaries, overhead, vendor margin, and project cash outlay separate.

To estimate eight months of wages for three roles, use annual medians. In May 2025, the U.S. [Bureau of Labor Statistics](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) reported median annual wages of USD 135,980 for software developers and USD 104,300 for software QA analysts and testers. **Two developers plus one QA role for eight months** represent roughly **USD 250,840 in direct salary-equivalent cost**, before product management, UX, DevOps, benefits, overhead, recruiting, or vendor margin are added.

The calculation illustrates the scale of the work, not what an agency would charge for DiffDocs. **The project concentrated under one technical owner responsibilities that, in another operating model, are commonly distributed across several roles**.

The recorded **USD 140** represents external cash outlay throughout the development of DiffDocs. The full economic picture also includes the value of professional time, the cost of hardware, electricity and connectivity, and the accumulated expertise that made its implementation possible.

## What changed was not only speed; it was the topology of coordination

Traditional teams have real advantages: specialization, peer review, organizational continuity, and parallel work. The more hands a decision passes through, the more important it is to convey its context. Follow a product decision through design, backend, frontend, QA, DevOps, and finally production. At each handoff, the challenge is to preserve the intent of the decision for whoever implements or verifies it.

DiffDocs reduced those handoffs: the person defining a decision could review its implementation. Technical ownership kept the architecture and acceptance criteria together; different models and tools took on implementation, review, or supporting tasks. That structure does not eliminate engineering. **It concentrates engineering accountability.**

If a specification is ambiguous, an agent can generate ambiguous code very quickly. If the data model is wrong, it can propagate the mistake across more files. If a shallow test confirms the wrong behavior, automation merely ships the error sooner. Useful productivity emerges when the loop closes: specification, implementation, validation, and evidence.

## The AI stack evolved while the product was being built

The shift did not happen all at once: manual work gave way to work assisted by tools and context. Early work relied heavily on Codex inside the editor, copy-paste, and manual execution. Then came Skills and MCP; later, CLINE/ROO, code indexing with local embeddings, and a multi-model strategy reduced dependence on a single provider.

The durable lesson is not to freeze tool names—they change too quickly—but to identify which capabilities changed the work:

- **repository context:** understanding files and relationships without re-explaining the project every turn.
- **tool use:** read to understand, edit to implement, execute and validate to verify.
- **specialization:** choose the model according to the task and the capability it requires.
- **continuity:** have alternatives to keep working when token limits, latency, or availability appeared.
- **auditability:** refusing to treat “done” as sufficient evidence.

Return to the contrast between Microsoft and METR. In a bounded task, the solution matters; in a mature repository, so do the affected dependencies. **AI does not supply a fixed productivity multiplier.** Its effect interacts with task type, context, expertise, and workflow design.

## Security built into development: verifiable controls before release

Security was not postponed until the end. In DiffDocs, part of the work was to integrate **verifiable pre-release controls**, so that security validation became part of the development cycle rather than a late checkpoint.

Instead of relying on a single final review, the project incorporated practices in line with widely recognized references such as [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) and [OWASP ASVS](https://owasp.org/projects/asvs). These included **secret scanning**, **SAST/DAST**, malware scanning for uploaded files, container hardening, **SBOM** tracking, security headers, and automated **release gates**.

The goal was to reduce risk and retain evidence that the controls had been executed. A test reports a result; a gate uses that result to decide whether the release can proceed.

Some controls have a direct operational purpose. [GitHub Push Protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) aims to block secrets before they enter repository history; CISA's 2025 guidance on [minimum SBOM elements](https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf) emphasizes maintaining component inventories for each version or update. One helps protect what goes into the repository; the other helps clarify what goes out in each release. Together they reduce blind spots, even though they do not guarantee the absence of vulnerabilities on their own.

## There is more engineering between “Upload” and “Diff” than the screen suggests

For the user, the interface summarizes the experience in four steps: upload, extraction and normalization, diff engine, results. Behind those four steps, the system validates type and size, scans files, prepares text, tables, and structure, routes heavy workloads, preserves history, and renders differences so users can focus on reviewing an understandable result.

That is also why the four colors matter: green indicates added content; yellow, modified; red, deleted; blue, moved. The machine makes the change easier to find. The reader decides what it means.

## What AI accelerated—and what still needed an owner

AI helped most where tasks were extensive but verifiable: scaffolding, refactors, test generation, codebase search, documentation, configuration, alternative exploration, and repetitive execution. It also made it possible to alternate between two different tasks: implementing a change and checking whether it met the requirements, without convening another team.

But when should a row appear as moved rather than deleted and added? If its contents stay the same and only its position changes, treating it as moved may provide more context for review. Recognizing a move preserves the relationship between versions; treating it as a separate deletion and addition can obscure it. Other decisions concerned tenant isolation, file security, queue assignment, and release-blocking conditions. Those were architecture, product, and risk decisions—not merely code generation.

That is the thesis that aged best: **AI reduced the cost of executing decisions, while increasing the value of formulating them clearly and verifying them rigorously.**

## The result today

DiffDocs is no longer a private experiment. The current public product runs in the browser, supports DOCX, PDF, XLSX, and CSV, offers welcome credits and visual comparison results, and presents privacy by design as part of the product experience. To see how those decisions translate to the interface, you can explore [DiffDocs](https://diffdocs.studios216.com/).

Individual capability has expanded, but team size also depends on each product's obligations and risks. Regulated systems, strict availability contracts, extremely sensitive data, or large organizations may still call for larger teams, specialization, separation of duties, and independent review.

## Five lessons that mattered more than any single model

**1. Context is as valuable as model quality.** A brilliant agent that does not understand the repository keeps asking, duplicates logic, and loses prior decisions.

**2. Speed without gates is not productivity.** A change only counts when it builds, passes tests, respects security, and preserves the product contract. I explore the distinction between executing and accepting a task in [AI Said “Done”. The Product Had a Different Opinion](/articles/en/ai-said-done/).

**3. Tools change; contracts survive.** Editors, models, and providers rotate. Specifications to guide, tests to verify, observability to monitor, and criteria to accept should remain.

**4. Provider backup is operational continuity, not model collecting.** Redundancy only matters if work can move without reconstructing the entire context.

**5. Human architecture remains the right bottleneck.** When producing code gets cheaper, deciding what to build, how to verify it, and when not to deploy becomes more valuable.

## Conclusion

DiffDocs shows how domain expertise, explicit architecture, AI agents, automation, and verifiable gates concentrated work that another operating model would have distributed across a much larger structure.

The interesting question is no longer “can AI write the code?” Measuring code volume tells us little without checking whether it meets the product’s needs. The harder question determines whether a product appears instead of a pile of files: **who keeps the mental model, the criteria, and the accountability when code becomes cheap to produce?**

DiffDocs became one practical answer. The product can be tested; what transfers to other projects is the architectural decisions, their limits, and how they were verified.
