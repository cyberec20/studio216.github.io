# Production readiness and controlled release

Working source code, a compiled application, an accepted candidate and a running production release are separate states. A successful local build does not by itself prove that the deployed system corresponds to that build.

## The release discipline

The project separates preparation from authorization. A release candidate is associated with a specific source state and build identity. The change record describes the intended behavior and verification limits. Deployment is a separately authorized operational action, followed by verification of the actual running services.

The project owner retains control of release authorization. AI-assisted work prepares changes, compares artifacts, executes permitted verification and produces deployment instructions; those activities are not equivalent to deciding to release the product.

## December 2026: from first public release to v1.0.3

DentiTrace first became publicly available on December 4, 2026. The release record distinguishes the application migration and public availability checks from later frontend optimization builds.

The owner reported that navigation over the internet felt slow. Investigation of the deployed experience and controlled browser comparisons supported a sequence of targeted frontend revisions. Instead of replacing the whole system or increasing server resources, the work retained the backend and clinical persistence contracts and concentrated on the observed frontend behavior.

The owner deployed the prepared frontend candidates and supplied operational verification results. Read-only browser spot checks then observed selected user journeys against the deployed application. The final source version was consolidated on December 5 as v1.0.3. See [C06 — online navigation and release comparison](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## What is verified after a release?

- The running release corresponds to the intended candidate.
- Application and supporting service readiness remain satisfactory in the observed checks.
- The changed user-facing behavior is present in the released frontend.
- Unrelated services and previously accepted behavior are preserved where the evidence supports that conclusion.
- Remaining limitations are identified rather than converted into blanket acceptance.

## Release evidence is bounded

The launch and later read-only observations establish public availability and selected operational behavior. They do not establish an exhaustive acceptance test of every authenticated workflow, all possible payment events or sustained production capacity under peak load.

The distinction protects the credibility of the engineering record. A reliable release process reports what was actually established, what was not measured and which decisions remain under human control.

See [release evolution](../docs/quality-and-evolution.md) and [case studies](case-studies.md).
