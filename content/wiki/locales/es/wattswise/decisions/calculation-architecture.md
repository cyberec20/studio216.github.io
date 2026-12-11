# Decisiones de arquitectura de cálculo

## D03 — Separar estado compartido, coordinación de módulos y matemáticas

**Contexto.** La refactorización de octubre de 2025 trasladó las fórmulas principales a un motor de cálculo e introdujo proveedores compartidos y por módulo.

**Elección.** En lugar de duplicar el estado local en cada pantalla, la arquitectura utiliza un almacén compartido y coordinación específica de módulo.

**Compromiso y resultado.** Los módulos necesitan dependencias y transiciones explícitas. La fuente corrobora los componentes principales, no el cumplimiento universal de cada regla histórica de arquitectura.

## D04 — Usar anclas de cálculo en lugar de un solucionador circular sin restricciones

**Contexto.** Tensión, corriente, P, Q, S y factor de potencia no pueden editarse todos de forma independiente manteniendo sus relaciones.

**Elección.** Las reglas de interacción definen la magnitud retenida según la edición. Un cambio de tensión conserva potencia aparente y deriva corriente; uno de potencia reactiva deriva potencia activa y factor de potencia desde la aparente.

**Compromiso y resultado.** Las anclas hacen explicable la interacción, pero exigen tratar deliberadamente la eficiencia y navegación. El proveedor y el motor implementan objetivos explícitos. Consulta [C02 — Diseñar cálculos bidireccionales de potencia](../engineering/case-studies.md#c02-designing-bidirectional-power-calculations).

## D05 — Preservar valores compartidos exactos entre módulos

**Contexto.** El registro de cambios del 21 de noviembre de 2025 documenta una deriva de potencia aparente al cambiar la tensión en Cortocircuito.

**Elección.** Conservar el ancla original de potencia aparente en lugar de reconstruirla desde valores redondeados en pantalla; restablecer la eficiencia residual en ediciones eléctricas pertinentes de módulos satélite.

**Compromiso y resultado.** El código actual contiene estas rutas, pero la corrección histórica no se ha repetido de forma independiente en un dispositivo. Consulta [C03 — Preservar el contexto eléctrico entre módulos](../engineering/case-studies.md#c03-preserving-electrical-context-across-modules).
