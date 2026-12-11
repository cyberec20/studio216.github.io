# Wiki de WattsWise

**Fuente de referencia:** aplicación Android v1.0.5 (build 7), julio de 2026. La fuente archivada coincide con los archivos locales inspeccionados de la aplicación. La distribución actual en la tienda y el comportamiento en dispositivos no se han confirmado de forma independiente.

WattsWise es una calculadora de ingeniería eléctrica diseñada para cálculos recurrentes, en lugar de pantallas de fórmulas aisladas. Conserva el contexto eléctrico entre herramientas relacionadas y mantiene una sesión de cálculo local. Este wiki explica el modelo implementado, sus límites y las decisiones que orientaron su desarrollo.

Para una revisión técnica del portafolio, comienza por las decisiones y casos de ingeniería enlazados más abajo. Para el uso práctico, explora las herramientas de cálculo o la guía de primeros pasos.


## Comienza por el cálculo que necesitas

| Pregunta | Guía |
| --- | --- |
| ¿Cómo se relacionan potencia, corriente y factor de potencia? | [Potencia y corriente](docs/power-and-current.md) · [Corrección del factor de potencia](docs/power-factor-correction.md) |
| ¿Qué caída de tensión o corriente de falla simplificada en la fuente debo estimar? | [Caída de tensión](docs/voltage-drop.md) · [Cortocircuito](docs/short-circuit.md) |
| ¿Qué referencia de conductor y ocupación de ductos necesito? | [Conductores](docs/conductors.md) · [Ocupación de ductos](docs/conduit-fill.md) |
| ¿Cómo interpreto cálculos de energía, aislamiento o desequilibrio? | [Energía](docs/energy-consumption.md) · [Aislamiento](docs/insulation-diagnostics.md) · [Desequilibrio](docs/three-phase-imbalance.md) |
| ¿Cómo comienzo o retomo una sesión de cálculo? | [Primeros pasos](docs/getting-started.md) · [Proyectos y acceso](docs/projects-and-access.md) |

## Comprende la ingeniería

Las [decisiones de arquitectura de cálculo](decisions/calculation-architecture.md) explican por qué los módulos comparten contexto y conservan sus propias relaciones matemáticas. Los [casos de ingeniería](engineering/case-studies.md) muestran las decisiones y verificaciones que sustentan este enfoque. Las guías describen herramientas de apoyo al cálculo, no un diseño eléctrico completo ni una evaluación de cumplimiento.

| Tema | Qué encontrarás |
| --- | --- |
| [Descripción del producto](docs/product-overview.md) | Nueve herramientas de cálculo y sus relaciones |
| [Primeros pasos](docs/getting-started.md) | Instalación, datos de entrada y flujo de trabajo cotidiano |
| [Potencia y corriente](docs/power-and-current.md) | Triángulo de potencia eléctrica y cálculos bidireccionales |
| [Caída de tensión](docs/voltage-drop.md) | Caída de tensión en CA y CC |
| [Corrección del factor de potencia](docs/power-factor-correction.md) | Compensación y estimación de condensadores |
| [Cortocircuito](docs/short-circuit.md) | Corriente de falla simplificada en los terminales de la fuente |
| [Conductores](docs/conductors.md) | Referencia de conductores AWG y métricos |
| [Ocupación de ductos](docs/conduit-fill.md) | Área de cables y ocupación de ductos |
| [Consumo de energía](docs/energy-consumption.md) | Energía y coste estimado |
| [Diagnóstico de aislamiento](docs/insulation-diagnostics.md) | DAR, PI y corrección por temperatura |
| [Desequilibrio trifásico](docs/three-phase-imbalance.md) | Desviación de corriente y componentes simétricas |
| [Preajustes y unidades](docs/presets-and-units.md) | Contexto eléctrico y localización |
| [Proyectos y acceso](docs/projects-and-access.md) | Persistencia local, intercambio de archivos y condiciones de acceso |
| [Arquitectura](docs/architecture.md) | Estado compartido y relaciones de cálculo |
| [Confianza y responsabilidades](docs/trust-and-responsibilities.md) | Hipótesis de cálculo e intercambio de datos |
| [Calidad y evolución](docs/quality-and-evolution.md) | Historial de versiones y evidencia de verificación |
| [Preguntas frecuentes](docs/faq.md) | Respuestas directas y enlaces del producto |
| [Decisiones de producto y arquitectura](decisions/index.md) | Decisiones de diseño priorizadas |
| [Ingeniería y coordinación de IA](engineering/index.md) | Ingeniería bajo dirección humana y casos de estudio |

[Instala WattsWise en Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) o consulta la [página oficial de WattsWise](https://studios216.com/wattswise/es/) para conocer sus funciones e información comercial. El [artículo sobre su desarrollo](https://studios216.com/articles/es/de-excel-a-wattswise-en-216-horas/) explica el problema de flujo de trabajo que le dio origen.

La documentación describe herramientas de apoyo al cálculo; el criterio profesional y los requisitos eléctricos aplicables siguen siendo indispensables.
