# Shared-state calculation architecture

WattsWise separates interface, calculation orchestration and mathematical logic with Flutter and Riverpod. The original project rules describe this arrangement as a shared data store plus module-specific brains.

| Component | Responsibility |
| --- | --- |
| Mobile interface | Collect user edits and display results |
| Module providers | Select targets, coordinate state and invoke calculations |
| Shared system state | Hold electrical context and module inputs and outputs |
| Calculation engine | Implement principal electrical formula relationships |
| Local persistence | Retain sessions and support serialization |
| Reference and access services | Supply preset and conductor data and determine conditional access |

## Information flow

A user edit reaches the module provider. The provider chooses an anchor, obtains the required values, invokes the engine and updates shared state. Related providers listen for selected dependencies and refresh their calculations. This is not a claim that every field is globally recalculated in one transaction.

Flutter presents screens, GoRouter defines navigation, and Hive provides local persistence. Providers still perform interaction-specific transformations, including efficiency and unit conversion, so the principal engine separation should not be interpreted as complete mathematical isolation.

See [calculation architecture decisions](../decisions/calculation-architecture.md) and [verification](../engineering/verification-and-regression.md).

## Follow a change between calculations

Start with known voltage, current and power factor in Power. When you move to Voltage Drop, the shared values provide context, while distance and impedance are additional inputs. If you edit the load current, check which quantities are now recalculated and recheck the assumptions of the next tool. Shared context reduces repeated entry; it does not remove the need to verify inputs. See [power and current](power-and-current.md) and [voltage drop](voltage-drop.md).
