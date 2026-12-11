# Verification and regression boundaries

Historical intent, source implementation, independent arithmetic and observed device behavior are different kinds of evidence. A correction recorded in a changelog is not equivalent to repeating its acceptance test.

| Evidence | Establishes |
| --- | --- |
| Original plan and addendum | Intended scope and documented alternatives |
| Reconciled source and archive | Implemented routes, relationships and access logic |
| Changelog | Reported historical changes |
| Independent arithmetic | Expected outputs for selected formula examples |
| Device and store evidence | Actual behavior and availability when obtained |

A power test specifies which value is anchored. Inter-module tests compare retained state. Voltage-drop tests specify units; diagnostic examples require valid denominators.

The original widget smoke test does not exercise calculation workflows. During the December 2026 wiki review, twelve targeted tests of copied original source passed in an isolated Flutter harness, including both imbalance modes, preservation of apparent power by the calculation engine, conductor-reference mapping and a selected JSON state round-trip. The arithmetic oracle was independent of the implementation. No exhaustive test coverage or universal correctness is inferred. Current device and commercial verification remain distinct from source reconciliation. See [quality and evolution](../docs/quality-and-evolution.md) and [case studies](case-studies.md).

## Interpret the numerical examples correctly

The twelve focused checks described in [quality and evolution](../docs/quality-and-evolution.md) were conducted on copied implementation components in an isolated harness. The worked examples in the practical guides are independent arithmetic. Neither constitutes a complete device, billing, rollout or field-installation test. Keep those evidence categories separate.
