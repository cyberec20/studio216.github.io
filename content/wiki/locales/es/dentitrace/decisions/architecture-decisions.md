# Decisiones de arquitectura e interacción

## D21 — Separar el contexto de clínica de la autoridad profesional y administrativa

**Origen del diseño.** Los requisitos de marzo situaron la membresía de clínica en el centro de la autorización; el plan de autoridad administrativa y clínica del 18 de junio y el diseño de sesiones de agosto refinaron la distinción entre propietario, equipo permanente y participante invitado.

**Contexto.** Una persona puede pertenecer a varias clínicas, y gestionar una clínica no es lo mismo que atender a un paciente. Una invitación temporal no equivale a membresía permanente.

**Alternativas y decisión.** El diseño registrado sustituyó la delegación general de sesión por colaboración específica de consulta y conservó responsabilidades administrativas y clínicas independientes. Cambiar de clínica modifica el espacio de trabajo, no la identidad del usuario.

**Fundamento y compromiso.** Mantener clínica, responsabilidad profesional y tarea autorizada como conceptos separados. Así los cambios de rol y contexto son explícitos, en lugar de tratar el rol de propietario como autoridad ilimitada. El coste es un modelo de autorización e interacción más exigente.

**Verificación y resultado.** La versión de noviembre incorporó el ciclo de vida de invitaciones y protecciones de revocación; v0.72 corrigió la selección de clínica tras revocación y v1.0.3 conserva lecturas sensibles al contexto. Son comportamientos publicados con evidencia de regresión seleccionada, no prueba de todas las combinaciones de permisos.

**Lectura relacionada.** [Membresía y delegación](../docs/collaboration.md#membership-and-delegation); [Contexto de clínica y permisos](../docs/trust-and-responsibilities.md#clinic-context-and-permissions); [C02 — Colaboración clínica: distribuir tareas sin confundir responsabilidades](../engineering/case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility).

## D23 — Mantener la coherencia entre cambios clínicos y su evidencia de auditoría

**Origen del diseño.** En octubre de 2026, el diseño de cancelación y eliminación exigió un motivo humano para acciones clínicas manuales seleccionadas, preservó registros históricos existentes y adoptó una sola transacción para el cambio cubierto y su entrada de auditoría. El 29 de octubre el propietario delimitó explícitamente el alcance.

**Contexto.** Una cancelación es tanto un cambio de información de atención como un evento sujeto a rendición de cuentas. Registrar solo uno de esos hechos puede distorsionar lo ocurrido.

**Alternativas y decisión.** El propietario mantuvo las operaciones clínicas manuales cubiertas, la proyección de auditoría pertinente y las obligaciones de regresión, en lugar de ampliar el trabajo a operaciones administrativas o de proveedores externos ajenas. El enfoque transaccional elegido vincula el cambio cubierto con su evidencia de auditoría.

**Fundamento y compromiso.** La consistencia importa más que una refactorización aparentemente exhaustiva. Exige comprobaciones deliberadas de rutas de fallo y operaciones concurrentes; no implica que todos los eventos de la aplicación tengan la misma semántica transaccional.

**Verificación y resultado.** La evidencia de octubre registra 25 comprobaciones PostgreSQL aisladas satisfactorias, seis escenarios Chromium y una ejecución posterior de regresión Python de 652 pruebas sin fallos. Las comprobaciones de base de datos incluyen escenarios seleccionados de rollback y cancelación concurrente de citas; no todas las familias clínicas se ejercitaron a través de un entorno HTTP completo.

**Lectura relacionada.** [Trazabilidad e información histórica](../docs/trust-and-responsibilities.md#traceability-and-historical-information); [C09 — Integridad transaccional y alcance de auditoría controlado](../engineering/case-studies.md#c09-transactional-integrity-and-controlled-audit-scope).

## D12 — Separar procesamiento documental de interacción clínica ordinaria

**Origen del diseño.** El 27 de noviembre de 2026, experimentos de procesamiento documental evaluaron el paralelismo de renderizado frente a la capacidad de respuesta ordinaria, seleccionando procesamiento acotado tras medir el compromiso.

**Contexto.** Una clínica debe poder continuar su interacción ordinaria mientras se realizan tareas documentales potencialmente más pesadas.

**Alternativas y decisión.** La investigación evaluó distintos niveles de paralelismo y consideró optimizar más el generador. Conservó procesamiento documental acotado y gestionado por separado, en vez de añadir paralelismo sin evidencia de beneficio.

**Fundamento.** Proteger la carga interactiva y ofrecer espera equitativa al trabajo documental conservando significado clínico e histórico de los documentos generados.

**Compromiso.** La admisión y espera equitativas pueden incrementar el tiempo de finalización de un lote. La velocidad de PDF individuales no es el único objetivo de optimización.

**Verificación y resultado.** Los experimentos controlados de renderizado y planificación respaldaron el mecanismo y la corrección documental en los escenarios evaluados. La latencia de lectura ordinaria bajo carga mixta mejoró en una comparación sintética, mientras algunos lotes documentales tardaron más. El diseño resultante se adoptó y se incluyó en la versión. No se infiere aceleración uniforme ni certificación de capacidad productiva.

**Lectura relacionada.** [Producción documental](../docs/architecture.md#producing-documents); [C04 — Procesamiento documental: optimizar la experiencia interactiva, no solo el rendimiento individual](../engineering/case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput).

## D10 — Un lienzo clínico y primitivas visuales reutilizables

**Origen del diseño.** El diseño dental y de interacción original eligió un solo lienzo de odontograma, gráficos vectoriales interactivos y plantillas dentales reutilizables. Las comparaciones de navegador de diciembre de 2026 evaluaron el coste de recuperar repetidamente gráficos.

**Contexto.** El profesional necesita una visión completa de la boca e interacción precisa con superficies individuales.

**Alternativas y decisión.** La especificación original rechazó explícitamente pestañas separadas por arcada a favor de un solo lienzo. También eligió gráficos vectoriales interactivos frente a imágenes estáticas y plantillas reutilizables frente a dibujos independientes para cada pieza. La apariencia visual y las superficies editables se trataron por separado.

**Fundamento.** Mantener visible el contexto clínico global, reducir navegación y proporcionar a cada superficie un objetivo de interacción fiable. Reutilizar primitivas visuales es compatible con identidades clínicas dentales distintas.

**Compromiso.** Los gráficos reutilizables requieren contratos coherentes de geometría, notación e interacción; los cambios de renderizado no pueden evaluarse únicamente por apariencia.

**Verificación y resultado.** La comparación controlada v1.0.2 de diciembre verificó geometría coincidente en cinco pares de escenarios. En el escenario de respaldo de dentición mixta con latencia simulada de 300 ms por solicitud, la disponibilidad del odontograma mejoró de 1691 a 998 ms, y las solicitudes lógicas SVG bajaron de 54 a dos. Cada escenario se muestreó una vez, no constituye un benchmark poblacional.

**Lectura relacionada.** [Carga y navegación del odontograma](../docs/dental-chart.md#online-interaction); [C06 — Navegación en línea: diagnosticar, comparar, mejorar, detenerse](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D13 — Mantener la actualidad en lugar de maximizar aciertos de caché

**Origen del diseño.** El 4 de diciembre de 2026, la investigación de navegación en línea evaluó qué solicitudes repetidas podían eliminarse sin comprometer actualidad de información clínica y financiera.

La investigación v1.0.3 consideró suprimir lecturas repetidas de paciente, consulta y catálogo de tratamientos. La decisión fue eliminar recuperación temprana innecesaria de preferencias y compartir trabajo pendiente equivalente, conservando lecturas actualizadas donde no se habían establecido garantías completas de vigencia.

Es una elección documentada de no aplicar caché indiscriminada. Intercambia una posible reducción modesta del trabajo de red por mayor confianza en que una nueva vista clínica o financiera utiliza información pertinente. La versión resultante redujo lecturas redundantes sin demostrar una mejora adicional sostenida de velocidad de navegación frente a v1.0.2.

Consulta [el caso de navegación en línea](../engineering/case-studies.md).

**Lectura relacionada.** [Actualidad y eficiencia](../docs/architecture.md#engineering-principles); [C06 — Navegación en línea: diagnosticar, comparar, mejorar, detenerse](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## D11 — Compartir un catálogo base conservando elecciones específicas de clínica

**Origen del diseño.** El diseño de catálogos comparó duplicación completa por clínica con una base compartida y modificaciones específicas de clínica. Se eligió la segunda para evitar duplicación innecesaria y simplificar mantenimiento de registros comunes.

**Contexto.** Los catálogos estándar de diagnóstico y tratamiento ofrecen un punto de partida útil, pero las clínicas necesitan personalización y precios propios permitidos.

**Alternativas.** La decisión comparó explícitamente duplicar un catálogo completo por clínica frente a compartir una base común y registrar solo diferencias específicas. Se rechazó duplicación completa por sobrecoste de almacenamiento y dificultad de mantenimiento.

**Decisión y fundamento.** Conservar una base común y aislar personalizaciones permitidas. Los títulos clínicos localizados se manejan como información de dominio en vez de colocar todo el catálogo en traducciones estáticas de interfaz.

**Compromiso.** Resolver valores base y personalizados exige pruebas dedicadas. La información histórica de tratamiento debe permanecer independiente de cambios posteriores del catálogo.

**Verificación y resultado.** La validación local de catálogos registró diez pruebas de navegador, doce pruebas unitarias frontend y once pruebas backend de catálogo satisfactorias. El flujo clínico público ofrece catálogos base con búsqueda y gestión de tratamientos propios de clínica por usuarios autorizados.

**Lectura relacionada.** [Catálogos de diagnóstico y tratamiento](../docs/clinical-care.md#catalogs); [Uso del catálogo de tratamientos](../docs/clinical-finances.md#treatment-plans-and-estimates).
