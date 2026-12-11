# Product & Architecture Decisions

DentiTrace v1.0.3 · Historical decision review · December 2026

The explorer prioritizes system-wide decisions first, followed by product design and supporting choices. This is a retrospective editorial ordering, not the chronological sequence in which the decisions were taken. Stable record identifiers remain unchanged.

A product is a series of choices about what information means, which responsibilities belong together, where complexity is justified and what must remain unchanged as a system evolves. These selected records reconstruct decisions from requirements, dated design records, implementation and validation evidence. They distinguish documented intent from retrospective interpretation. A requirement is not evidence of delivery; a completed test is not evidence for every possible use.

| Decision area | Central question |
| --- | --- |
| [Product vision and scope](product-vision-and-scope.md) | Why build a dental workspace rather than a broader administrative suite? |
| [Clinical design](clinical-design-decisions.md) | How should dental identity, findings and historical documents retain meaning? |
| [Architecture and interaction](architecture-decisions.md) | How can reuse and workload separation preserve responsiveness? |
| [Commercial design](commercial-design-decisions.md) | How should clinic access, payment providers and patient finances relate? |
| [Evolution and trade-offs](evolution-and-tradeoffs.md) | How did evidence change the original assumptions? |

The [engineering section](../engineering/index.md) explains the human-led AI-assisted process behind these choices. The original requirements, decision records and test receipts are private. Each design origin summarizes the relevant historical proposition in plain English; related links lead to the corresponding public explanation or case, not to the original private evidence. Dates and verification scope are retained so that documented decisions, retrospective interpretations and observed results remain distinct.

[Return to the project wiki](../index.md)

## Read decisions by the problem they address

For record continuity, notation and professional responsibility, see [clinical design decisions](clinical-design-decisions.md). For workspace boundaries and component relationships, see [architecture decisions](architecture-decisions.md). For access and payment-provider separation, see [commercial design decisions](commercial-design-decisions.md). The prioritized decision list retains its identifiers and rationale.
