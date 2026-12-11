# Pensamiento estructurado y toma de decisiones

La ingeniería bajo dirección humana exige decidir qué problema merece intervención, evaluar alternativas y controlar la transición de análisis a implementación. Los registros fechados muestran varias formas explícitas de análisis estructurado, además de requisitos y pruebas de regresión. Es una reconstrucción de práctica documentada, no afirma que el propietario redactara manualmente cada respuesta analítica.

## Razonar antes de implementar

Los requisitos de producto y UX de marzo definieron problema, alcance clínico y objetivos de interacción antes de implementar. El plan de migración de abril separó reutilización de la base SaaS del nuevo frontend dental. Para junio, el diseño de autoridad administrativa y clínica estableció límites que el trabajo posterior debía preservar.

El plan del 18 de junio ya registraba búsqueda complementaria que combinaba grafos de dependencias, búsqueda de código e inspección directa de archivos, con alternativa cuando fallaba recuperación. Antecede la combinación posterior; no establece que se usara cada índice actual desde el comienzo.

En agosto, la conciliación dirigida por el propietario eliminó trabajo ya existente en lugar de tratar el plan como instrucción de reescribirlo. La distinción entre meta deseable, brecha real y cambio autorizado siguió siendo esencial.

## Six Hats y Design Thinking

La revisión del 14 de agosto de datos clínicos reales y de demostración separó explícitamente hechos, percepción, riesgos, beneficios, alternativas y disposición final mediante Six Hats. Design Thinking examinó luego las tareas del administrador de clínica y receptor del informe: explorar sin riesgo cuando faltan datos reales o inspeccionar evidencia operativa real.

| Perspectiva | Aplicación registrada |
| --- | --- |
| Hechos | Identificar datos reales y ficticios disponibles y panel existente. |
| Percepción | Evitar confundir una demostración con actividad real de clínica. |
| Riesgos | Evitar agregados mezclados y documentos exportados engañosos. |
| Beneficios | Permitir aprendizaje seguro sin sacrificar confianza. |
| Alternativas | Comparar respaldo silencioso, vistas mezcladas y selección explícita. |
| Disposición | Adoptar orígenes distintos con respaldo explícito etiquetado. |

Una revisión separada de Design Thinking sobre historia clínica preguntó qué información pertenece al paciente, a la consulta de hoy o al pasado registrado. Rechazó una sola superficie que mezclaba responsabilidades de perfil, consulta y receta. Consulta [C07 — pensamiento estructurado](case-studies.md#c07-structured-thinking-in-product-decision-making) y [D22 — atención longitudinal](../decisions/clinical-design-decisions.md#d22-separate-longitudinal-care-from-encounter-evidence).

## Visualización de datos como contrato semántico

La revisión DataViz del 15 de agosto organizó estadísticas alrededor de preguntas analíticas antes de elegir gráfico. Unidades, origen de datos, moneda, color significativo, leyendas y equivalentes textuales formaron parte del diseño. El objetivo no era novedad visual sino interpretación que conserve significado en aplicación e informe. Consulta [D24 — significado y origen de analítica](../decisions/product-vision-and-scope.md#d24-design-analytics-around-the-meaning-and-origin-of-data).

## Múltiples perspectivas analíticas

La revisión de octubre de un plan de mantenimiento registró un Council con perspectivas de producto, arquitectura, seguridad, QA y lector externo. Cuestionó una afirmación anterior de preparación, identificó que evidencia planificada no equivalía a ejecutada y mantuvo requisito de autorización previa a implementación. Fue revisión analítica asistida por IA, no panel humano independiente de certificación. Los hallazgos técnicos sensibles no se reproducen aquí deliberadamente.

Las decisiones de formularios de especialidad de octubre distinguen tres capas de aceptación: vista previa interactiva de diseño, inspección del propietario de formularios implementados y verificación técnica separada. El 29 de octubre, el propietario conservó explícitamente campos ortodónticos descriptivos junto a medidas numéricas. La aceptación visual registrada no aprobaba por sí misma cada comprobación técnica o de persistencia. Es un ejemplo concreto de juicio humano que gobierna implementación asistida por IA, sin convertir la vista previa en sustituto del software funcional.

El diseño protésico de noviembre registra pasadas distintas de Six Hats, Design Thinking y Council, con conclusiones aceptadas propagadas a requisitos y pruebas. Consulta [C11 — diseño semántico del odontograma](case-studies.md#c11-semantic-odontogram-design).

## Análisis causal y acción proporcional

Comparar la misma comprobación fallida frente a una revisión de referencia, separar problemas de datos de prueba del comportamiento de aplicación y acotar una intervención a la necesidad verificada son técnicas complementarias. La decisión de alcance de auditoría de octubre y la investigación de regresión de noviembre muestran estas prácticas en dominios distintos. Consulta [C08 — regresión diferencial](case-studies.md#c08-differential-regression-investigation) y [C09 — integridad transaccional](case-studies.md#c09-transactional-integrity-and-controlled-audit-scope).

El propietario conserva autoridad sobre alcance y aceptación. Los agentes contribuyen análisis técnicos y estructurados, y se contrastan conclusiones con la implementación real. Una etiqueta metodológica no demuestra corrección de una decisión; su valor está en alternativas explícitas, fundamento, restricciones observables y evidencia resultantes.
