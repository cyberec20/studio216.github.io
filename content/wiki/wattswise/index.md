# WattsWise — Project Wiki

**Source reference:** Android application v1.0.5 (build 7), July 2026. The archived source agrees with the inspected local application files. Current store rollout and device behavior are not independently confirmed.

WattsWise is an electrical engineering calculator designed around recurring calculations rather than isolated formula screens. It carries electrical context between related tools and retains a local calculation session. This wiki explains the implemented model, its boundaries, and the decisions behind its development.

For a technical portfolio review, begin with the featured decisions and cases above. For practical use, start with the calculation tools or the getting-started guide.

| Topic | What you will learn |
| --- | --- |
| [Product overview](docs/product-overview.md) | Nine calculation tools and their relationships |
| [Getting started](docs/getting-started.md) | Installation, inputs and everyday workflow |
| [Power and current](docs/power-and-current.md) | Electrical power triangle and bidirectional calculations |
| [Voltage drop](docs/voltage-drop.md) | AC and DC voltage loss |
| [Power factor correction](docs/power-factor-correction.md) | Compensation and capacitor estimates |
| [Short circuit](docs/short-circuit.md) | Simplified source-terminal fault current |
| [Conductors](docs/conductors.md) | AWG and metric conductor reference |
| [Conduit fill](docs/conduit-fill.md) | Cable area and conduit occupancy |
| [Energy consumption](docs/energy-consumption.md) | Energy and estimated cost |
| [Insulation diagnostics](docs/insulation-diagnostics.md) | DAR, PI and temperature correction |
| [Three-phase imbalance](docs/three-phase-imbalance.md) | Current deviation and symmetrical components |
| [Presets and units](docs/presets-and-units.md) | Electrical context and localization |
| [Projects and access](docs/projects-and-access.md) | Local persistence, file exchange and access conditions |
| [Architecture](docs/architecture.md) | Shared state and calculation relationships |
| [Trust and responsibilities](docs/trust-and-responsibilities.md) | Calculation assumptions and data sharing |
| [Quality and evolution](docs/quality-and-evolution.md) | Version history and verification evidence |
| [FAQ](docs/faq.md) | Direct answers and product links |
| [Product & Architecture Decisions](decisions/index.md) | Prioritized design choices |
| [Engineering & AI Orchestration](engineering/index.md) | Human-led engineering and cases |

[Install WattsWise on Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) or read the [official WattsWise product page](https://studios216.com/wattswise/) for features and commercial information. The [development article](https://studios216.com/articles/en/from-spreadsheets-to-wattswise-in-216-hours/) explains the original workflow problem.

The documentation describes calculation support, not a substitute for professional judgment or applicable electrical requirements.
