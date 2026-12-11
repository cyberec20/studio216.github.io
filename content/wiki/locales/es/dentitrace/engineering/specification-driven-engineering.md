# Ingeniería guiada por especificaciones

## Requisitos como jerarquía

Los requisitos originales se dividieron en documentos complementarios: una base SaaS reutilizable, especificación de producto dental, especificación de motor clínico, especificación de pagos y principios UX. Esta separación distingue intención de producto de comportamiento de dominio, reglas comerciales y diseño de interacción.

Un requisito debe indicar qué resultado necesita el producto y qué restricciones deben cumplirse. Una decisión de diseño explica un enfoque elegido. Un plan convierte esa decisión en trabajo acotado. Un criterio de aceptación describe cómo observar su resultado. La evidencia de implementación demuestra lo realmente alcanzado.

El protocolo QA de marzo ya documentaba definición de terminado, verificación selectiva y regla de detenerse y explicar ante expansión inesperada de alcance. La planificación posterior introdujo registros explícitos que conectan decisiones, tareas, criterios de aceptación y verificación.

## Del requisito a la prueba: notación histórica

| Capa | Ejemplo |
| --- | --- |
| Requisito de producto | Admitir registro dental con notación internacionalmente significativa |
| Contrato de dominio | Mantener identidad dental canónica y mapear convenciones de presentación |
| Decisión fechada | Preservar notación propia de la consulta en revisión histórica posterior |
| Implementación | Resolver contexto activo e histórico del odontograma de forma coherente |
| Aceptación | Verificar notación elegida en la vista histórica real y PDF correspondiente |
| Límite de evidencia | Un escenario local satisfactorio demuestra el registro probado, no todos los documentos clínicos de producción |

Esta cadena es más sólida que una lista que afirma que existe una función de notación. Consulta [D05 — identidad dental y notación](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation) y [C01 — información clínica histórica](case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## Gobernanza estructurada posterior

Para los registros de planificación de agosto y octubre, SpecForge se usa explícitamente para comprobar relaciones entre alcance, decisiones, tareas, criterios de aceptación y evidencia. Su función es gobernanza y trazabilidad; no es oráculo clínico ni sustituye pruebas ejecutables.

Un prototipo ilustrativo, estado de tarea completada y validador satisfactorio son artefactos distintos. El trabajo de formularios de especialidad ([D08 — juicio profesional](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)) muestra que la revisión visual humana podía pasar mientras el cierre técnico permanecía abierto. También documenta distinguir ilustración de planificación del código real de aplicación y reparar un problema genuino de foco de teclado en vez de descartarlo como artefacto de validación.

## Mantener honesta la especificación

Cuando la inspección muestra un elemento ya implementado, replantea el trabajo alrededor del requisito restante real. Cuando se supera una propuesta histórica, consérvala como contexto histórico en lugar de implicar que describe la versión. No reescribas una condición de aceptación solo para pasar una prueba.

El proceso busca reducir ambigüedad entre dirección humana y ejecución delegada, no maximizar registros administrativos. El nivel de gobernanza debe corresponder al riesgo y complejidad del cambio.

Consulta [evolución de decisiones](../decisions/evolution-and-tradeoffs.md) y [verificación](verification-and-regression.md).

## Un criterio necesita una comprobación correspondiente

Por ejemplo, un registro histórico debe conservar su nomenclatura dental propia cuando la clínica cambia después su preferencia. Una comprobación puede comparar la misma atención ficticia antes y después del cambio, y luego su nomenclatura visible y presentación documental. Esto ilustra la relación entre requisito y evidencia; no demuestra la corrección de todos los documentos históricos. Consulta [verificación y regresión](verification-and-regression.md).
