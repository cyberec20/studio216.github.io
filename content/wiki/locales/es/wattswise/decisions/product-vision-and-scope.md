# Decisiones de visión y alcance del producto

## D01 — Sustituir la transferencia repetida de datos por un contexto de cálculo conectado

**Contexto.** El trabajo eléctrico repetitivo implicaba localizar hojas de cálculo, comprobar hipótesis y trasladar valores entre herramientas.

**Alternativas y elección.** En lugar de pantallas de fórmulas independientes, el plan de octubre de 2025 eligió cálculos interconectados con contexto persistente para reducir la introducción repetitiva.

**Compromiso y resultado.** El estado compartido reduce duplicación, pero introduce obligaciones de consistencia. La implementación conciliada contiene estado compartido y proveedores de módulo; no se infiere una reducción medida del tiempo de tarea. Consulta [arquitectura](../docs/architecture.md) y [C01 — De hojas de cálculo a cálculos conectados](../engineering/case-studies.md#c01-from-spreadsheets-to-connected-calculation).

## D02 — Priorizar cálculos recurrentes sobre automatización integral del diseño

**Contexto.** El plan maestro enumeraba cálculos de motores, iluminación y demanda junto con herramientas centrales.

**Elección.** La adenda pospuso explícitamente el dimensionamiento integral de conductores a favor de una referencia AWG/métrica. El caso histórico también describe priorizar las herramientas centrales sobre un alcance más amplio.

**Compromiso y resultado.** Nueve destinos de cálculo cubren un conjunto delimitado de tareas. La fuente corrobora el alcance implementado, no todos los motivos históricos del aplazamiento. Consulta [descripción del producto](../docs/product-overview.md).
