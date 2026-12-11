# Gobernanza de la implementación

## Cambiar el comportamiento previsto, no todo lo que lo rodea

El protocolo QA de marzo documenta un enfoque quirúrgico: inspeccionar efectos secundarios potenciales antes de editar, preservar flujos ajenos y detenerse para explicar ampliaciones inesperadas de alcance. La planificación posterior añadió límites explícitos, criterios de aceptación y evidencia de verificación.

En la práctica, una intervención debe tener propósito acotado, estado de referencia, conjunto definido de cambios y condiciones observables de aceptación. No debe sobrescribirse trabajo existente solo porque un agente lo encuentre durante una tarea nueva.

## Una intervención correctiva documentada: 30 de octubre

Una auditoría anterior introdujo comportamiento adicional en un flujo multilingüe existente de catálogo de tratamientos. El cambio excedió el alcance funcional autorizado y falló una prueba de navegador existente.

El propietario dirigió una restauración acotada, en vez de aceptar el cambio como mejora incidental. La corrección asistida por IA restauró la fuente pertinente frente a la revisión de referencia, conservó cambios ajenos y verificó de nuevo el flujo existente. La reconstrucción local y comprobaciones de servicios formaron parte de la verificación. Consulta [C03 — desviación y corrección de alcance](case-studies.md#c03-correcting-an-agents-scope-deviation).

El aprendizaje no es ignorar recomendaciones de auditoría. Es distinguir una recomendación de la autorización para cambiar comportamiento de producto. Un cambio material debe evaluarse en su contexto y aprobarse antes de incorporarse al producto.

## Las decisiones tienen distintos niveles de autoridad

Un requisito puede expresar una meta. Un agente puede proponer implementación. Una decisión del propietario puede aprobar un compromiso material. Una prueba puede demostrar un escenario. Una autorización de publicación puede permitir despliegue. Son autoridades diferentes.

La ampliación de especialidades de octubre ilustra la distinción: aprobar formularios representativos no era permiso para cambios ajenos ni evidencia de cada criterio técnico. La revisión de diseño mantuvo aceptación visual del propietario separada de implementación y cierre técnico. Consulta [D08 — juicio profesional](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules).

## Control proporcional

La replanificación de interfaz de agosto eliminó trabajo ya existente y concilió evidencia antes de iniciar cambios ([D17 — conciliar antes de planificar](../decisions/evolution-and-tradeoffs.md#d17-reconcile-before-planning-new-work)). La optimización de diciembre utilizó diferencias focalizadas de fuente y reutilizó evidencia anterior pertinente ([C06 — navegación en línea](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop)).

Estos controles buscan hacer fiable el trabajo delegado, no generar actividad administrativa por sí misma. Un cambio acotado requiere investigación acotada y verificación focalizada; un contrato compartido amplio exige evidencia más extensa.

Consulta [verificación y regresión](verification-and-regression.md) y [casos de estudio](case-studies.md).
