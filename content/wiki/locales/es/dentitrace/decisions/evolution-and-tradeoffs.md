# Evolución y compromisos de diseño

Los requisitos originales son un registro de intención, no una descripción de la versión final. La historia de desarrollo contiene cambios explícitos de alcance, refinamientos y decisiones de preservar comportamiento existente.

## D17 — Conciliar antes de planificar trabajo nuevo

**Origen del diseño.** En agosto de 2026, inspeccionar la implementación existente de interfaz y accesibilidad reveló que tareas planificadas ya estaban presentes. El propietario redirigió el plan al trabajo restante.

El plan revisado de interfaz y accesibilidad conservó solo el trabajo que seguía siendo necesario. La evidencia de atribución incierta debía conciliarse antes de implementar o cerrar.

La decisión es significativa porque el artefacto de planificación no se trató como más autorizado que el repositorio real. Reescribir un plan para reflejar la realidad es distinto de reescribir criterios de aceptación para hacer parecer completa una implementación incompleta.

**Lectura relacionada.** [Control proporcional de implementación](../engineering/implementation-governance.md#proportional-control).

## D19 — Equilibrar eficiencia y corrección clínica

**Origen del diseño.** Después del lanzamiento del 4 de diciembre de 2026, comparaciones de navegación en línea mostraron oportunidades de reducir trabajo repetido. La investigación final conservó solicitudes cuya eliminación podía comprometer actualidad.

La optimización en línea de diciembre partió de fricción observada en la navegación. El trabajo acumulado separó lecturas independientes, conservó el espacio del paciente y redujo solicitudes repetidas de gráficos dentales. Investigaciones posteriores mantuvieron ciertas lecturas actualizadas en vez de eliminarlas sin un contrato de validez suficiente.

Es un ejemplo de decisión de detenerse basada en evidencia. La última mejora de versión tuvo un beneficio medible en número de solicitudes, pero no se estableció una mejora adicional sostenida de latencia. El resultado es eficiencia arquitectónica, no otra aceleración afirmada.

**Lectura relacionada.** [D13 — Mantener actualidad en vez de maximizar aciertos de caché](architecture-decisions.md#d13-maintain-freshness-rather-than-maximizing-cache-hits); [C06 — Navegación en línea: diagnosticar, comparar, mejorar, detenerse](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D18 — Ampliar selectivamente, no de forma mecánica

**Origen del diseño.** Los formularios de especialidad y diagnósticos codificados eran inicialmente objetivos de fases posteriores. El diseño clínico posterior seleccionó y refinó las capacidades del espacio publicado.

Los requisitos dentales iniciales situaron documentación de especialidad y diagnósticos codificados en fases posteriores. Pasaron a formar parte del espacio publicado. Su diseño se refinó mediante decisiones explícitas sobre campos, contexto histórico y renderizado, no simplemente activando todos los elementos propuestos.

Los documentos originales de producto también contienen aspiraciones y exclusiones. Solo se describen capacidades publicadas en el [wiki funcional](../index.md). Las exclusiones históricas son útiles aquí cuando explican una elección sustantiva, no como inventario de trabajo inconcluso.

**Lectura relacionada.** [Formularios clínicos publicados](../docs/clinical-care.md#clinical-forms); [Catálogos diagnósticos](../docs/clinical-care.md#catalogs); [D08 — Capturar juicio profesional sin inventar reglas clínicas](clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules).

## Cronología de decisiones seleccionadas

| Período | Evolución documentada |
| --- | --- |
| Marzo de 2026 | Reutilizar la base SaaS; definir dominio dental, odontograma interactivo y principios de QA |
| Julio–agosto de 2026 | Refinar configuración de clínica, personalización de catálogos, permisos clínicos y colaboración en sesiones |
| Octubre de 2026 | Ampliar formularios de especialidad, conservar notación histórica y contexto de consentimiento, corregir cambios fuera de alcance |
| Noviembre de 2026 | Refinar representación de prótesis, trabajo clínico paralelo, comportamiento comercial independiente del proveedor y procesamiento documental |
| Diciembre de 2026 | Publicar, comparar comportamiento en línea y consolidar v1.0.3 |

La secuencia describe hitos registrados, no afirma que todos los requisitos propuestos se entregaran según su calendario original. Consulta [gobernanza de ingeniería](../engineering/implementation-governance.md) y [casos de estudio](../engineering/case-studies.md).
