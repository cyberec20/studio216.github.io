# Product & Architecture Decisions

Explore the decisions in professional order: the shared-state architecture, bidirectional calculation rules and preservation of electrical context come first. Each record distinguishes the chosen design, its rationale, trade-offs and implementation evidence from historical intent.

| Decision area | Central question |
| --- | --- |
| [Calculation architecture](calculation-architecture.md) | How do shared state, calculation anchors and cross-module consistency work? |
| [Product vision and scope](product-vision-and-scope.md) | Which recurring jobs justify a connected tool? |
| [Electrical design](electrical-design-decisions.md) | Which assumptions belong in each calculation? |
| [Commercial design](commercial-design-decisions.md) | How do local work and conditional access coexist? |
| [Evolution and trade-offs](evolution-and-tradeoffs.md) | How did implementation refine the design? |

For the distinction between historical records, source behavior and controlled tests, see [verification and regression](../engineering/verification-and-regression.md).

## Read decisions by calculation or product question

For shared inputs and calculation anchors, see [calculation architecture](calculation-architecture.md). For conductor references, regional context and imbalance, see [electrical design](electrical-design-decisions.md). For local files and conditional access, see [commercial design](commercial-design-decisions.md).
