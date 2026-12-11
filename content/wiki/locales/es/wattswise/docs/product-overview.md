# Herramientas de cálculo eléctrico y alcance del producto

WattsWise organiza los cálculos eléctricos recurrentes alrededor de un contexto técnico compartido. La aplicación Android de referencia cuenta con nueve destinos de cálculo; algunas herramientas y modos avanzados están sujetos a condiciones de acceso.

| Herramienta (nombre en la aplicación cuando difiere) | Propósito |
| --- | --- |
| [Potencia y corriente (Power)](power-and-current.md) | Relacionar V, I, kW, kVAR, kVA y factor de potencia |
| [Caída de tensión](voltage-drop.md) | Estimar la pérdida de tensión en conductores en CA o CC |
| [Corrección del factor de potencia (PF Correction)](power-factor-correction.md) | Explorar la compensación reactiva |
| [Cortocircuito](short-circuit.md) | Estimar la corriente de falla en los terminales de la fuente |
| [Conductores (AWG y sistema métrico)](conductors.md) | Consultar referencias nominales AWG, kcmil y métricas |
| [Ocupación de ductos](conduit-fill.md) | Comparar las áreas transversales ocupada y disponible |
| [Consumo de energía](energy-consumption.md) | Estimar energía y coste de distintas cargas |
| [Diagnóstico de aislamiento (Insulation Diagnosis)](insulation-diagnostics.md) | Calcular relaciones de resistencia en función del tiempo y ajuste por temperatura |
| [Desequilibrio trifásico (Imbalance)](three-phase-imbalance.md) | Analizar magnitudes y componentes fasoriales en las condiciones previstas |

## Flujo de cálculo conectado

Un cálculo de potencia puede suministrar corriente, tensión y factor de potencia al cálculo de caída de tensión. Una modificación en una pantalla relacionada puede cambiar las magnitudes eléctricas compartidas; las tareas independientes mantienen sus propios datos dentro de la sesión. Los preajustes regionales, la persistencia local, la localización en inglés y español y las herramientas de archivos de proyecto respaldan este flujo.

El plan inicial contemplaba cálculos adicionales de motores, iluminación y demanda. La navegación conciliada no acredita esas funciones, por lo que no se presentan como entregadas. Consulta [arquitectura](architecture.md), [primeros pasos](getting-started.md) y [proyectos y acceso](projects-and-access.md).

## ¿Qué herramienta responde a cada pregunta?

Comienza por [potencia y corriente](power-and-current.md) para el contexto compartido de carga, [caída de tensión](voltage-drop.md) para la pérdida de tensión del conductor o [cortocircuito](short-circuit.md) para la estimación simplificada en la fuente. Para referencias de instalación utiliza [conductores](conductors.md) y [ocupación de ductos](conduit-fill.md). Para otras preguntas consulta [energía](energy-consumption.md), [diagnóstico de aislamiento](insulation-diagnostics.md), [desequilibrio trifásico](three-phase-imbalance.md) y [corrección del factor de potencia](power-factor-correction.md). Son comprobaciones distintas; sus resultados no constituyen un diseño completo.
