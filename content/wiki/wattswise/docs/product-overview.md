# Electrical calculation tools and product scope

WattsWise organizes recurring electrical calculations around shared technical context. Its reference Android application contains nine calculation destinations; certain tools and advanced modes are entitlement-controlled.

| Tool (application label where different) | Purpose |
| --- | --- |
| [Power and current (Power)](power-and-current.md) | Relate V, I, kW, kVAR, kVA and power factor |
| [Voltage drop](voltage-drop.md) | Estimate conductor voltage loss in AC or DC |
| [Power factor correction (PF Correction)](power-factor-correction.md) | Explore reactive compensation |
| [Short circuit](short-circuit.md) | Estimate source-terminal fault current |
| [Conductors (AWG and metric)](conductors.md) | Consult nominal AWG, kcmil and metric references |
| [Conduit fill](conduit-fill.md) | Compare occupied and available cross-sectional area |
| [Energy consumption](energy-consumption.md) | Estimate energy and cost across loads |
| [Insulation diagnostics (Insulation Diagnosis)](insulation-diagnostics.md) | Calculate time-resistance ratios and temperature adjustment |
| [Three-phase imbalance (Imbalance)](three-phase-imbalance.md) | Analyze magnitudes and conditional phasor components |

## Connected workflow

A power calculation can supply current, voltage and power factor to a voltage-drop calculation. An edit in a related screen may change shared electrical quantities; independent tasks retain their own entries within the session. Regional presets, local persistence, English and Spanish localization and project-file tools support this workflow.

The original plan included additional motor, lighting and demand calculations. These are not established by the reconciled navigation and are not presented as delivered features. See [architecture](architecture.md), [getting started](getting-started.md) and [projects and access](projects-and-access.md).

## Which tool answers which question?

Start with [power and current](power-and-current.md) for shared load context, [voltage drop](voltage-drop.md) for conductor loss, or [short circuit](short-circuit.md) for the simplified source estimate. For installation references use [conductors](conductors.md) and [conduit fill](conduit-fill.md). For other questions see [energy](energy-consumption.md), [insulation diagnostics](insulation-diagnostics.md), [imbalance](three-phase-imbalance.md) and [power factor correction](power-factor-correction.md). These are distinct checks; their results do not constitute a complete design.
