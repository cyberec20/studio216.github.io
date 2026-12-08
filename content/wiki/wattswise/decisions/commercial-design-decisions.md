# Commercial access and local project decisions

## D09 — Retain local context and make project exchange explicit

**Context.** The original plan described a technical notebook to reduce repeated entry.

**Choice.** Use Hive for local session state and JSON serialization with native sharing and file selection for project exchange.

**Trade-off and outcome.** Explicit files support portability without establishing a managed cloud repository. The source establishes the mechanism, not compatibility with every historical format. See [projects and access](../docs/projects-and-access.md).

## D10 — Separate basic use, temporary access and paid entitlements

**Context.** Development plans introduced rewarded access and PRO purchase handling in stages.

**Choice.** Keep access checks separate from principal mathematics. Some screens and modes use temporary access or PRO status; project exchange is presented as a PRO capability.

**Trade-off and outcome.** Access changes need deliberate UI handling and external services. The implementation supports the mechanism, not current live commercial fulfillment.
