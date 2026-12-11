# Engineering quality and version evolution

The wiki is based on reconciled source version 1.0.5 build 7. Historical plans establish intent, not feature availability.

| Period | Documented evolution |
| --- | --- |
| October 2025 | Consolidated planning and separation of calculation logic from UI |
| October–November 2025 | Shared state, power anchors, module expansion and interaction refinements |
| November 2025 | Local persistence, project sharing, conditional access and release preparation |
| December 2025 | Recorded application measurement integration |
| July 2026 | Version 1.0.5 build 7 dependency and Android billing modernization |

## Evidence limits

The reviewed archive and local source agree across inspected application files. The original widget test is a basic smoke assertion rather than a functional regression suite; the numerical examples are independent arithmetic illustrations, not device screenshots.

In the December 2026 wiki review, twelve focused tests ran against copies of the original Dart engine, conductor reference and shared-state model in an isolated Flutter harness. All twelve passed: power and anchoring, voltage drop, power-factor triangles, short circuit, conduit fill, energy, insulation ratios, current imbalance in both modes, conductor mapping and selected JSON state restoration. These component checks do not establish complete UI, access or device behavior.

Current store rollout, live purchases, all device interactions and exhaustive edge cases are not certified by this review. See [verification](../engineering/verification-and-regression.md) and [case studies](../engineering/case-studies.md).
