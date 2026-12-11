# Casos de estudio: decisiones bajo dirección humana

Estos casos resumen decisiones de producto fechadas, resultados de implementación y comprobaciones de publicación. La evidencia original permanece privada; los enlaces llevan a resúmenes públicos de decisiones y flujos. La contribución del propietario se identifica donde está respaldada; la ejecución asistida por IA no se representa como trabajo escrito manualmente. Las métricas describen sus entornos de prueba particulares.

## C03 — Corregir una desviación de alcance de un agente

**Problema.** Una intervención derivada de auditoría cambió el comportamiento de un flujo existente de traducción del catálogo de tratamientos más allá del alcance autorizado. La prueba anterior de navegador falló.

**Intervención humana.** El 30 de octubre, el propietario dirigió la restauración del comportamiento afectado en lugar de aprobar un rediseño funcional ajeno.

**Trabajo asistido por IA y control.** La corrección comparó archivos modificados con la revisión de referencia, restauró solo el comportamiento fuera de alcance y preservó trabajo ajeno. El flujo anterior se utilizó como oráculo de verificación en vez de reescribirlo para aceptar el nuevo comportamiento.

**Evidencia.** La intervención correctiva del 30 de octubre de 2026 comparó el código afectado con la revisión anterior, restauró el flujo original, repitió la prueba de navegador fallida y verificó la reconstrucción local. La prueba pasó tras restaurar.

**Resultado y aprendizaje.** La propuesta de mejora de un agente no es por sí misma autoridad para cambiar un producto. Una coordinación eficaz exige poder rechazar un resultado, recuperar la referencia y establecer que la corrección preservó el comportamiento previsto.

**Aceptación visual y técnica separadas.** En octubre, el propietario aprobó una vista previa de diseño de formularios de especialidad y después inspeccionó formularios activos e históricos en la aplicación implementada. Conservó campos ortodónticos descriptivos y aclaró que vista previa visual y producto funcional eran dos ámbitos distintos de aceptación. La evidencia técnica histórica registra sus propios límites, incluido un escenario de escritura no ejecutado en una etapa anterior. El acuerdo visual no cerró automáticamente la verificación de ingeniería.

**Una práctica recurrente de gobernanza.** En agosto, el propietario retiró de un plan de interfaz trabajo ya implementado tras conciliar el repositorio. El 29 de octubre delimitó explícitamente la intervención de auditoría clínica al alcance útil y verificado. La corrección del día siguiente demuestra la misma distinción entre trabajo autorizado y sugerencia de un agente. Son intervenciones diferentes, no un incidente continuo. Consulta [C09 — alcance controlado de auditoría](#c09-transactional-integrity-and-controlled-audit-scope).

**Lectura relacionada.** [Corrección dirigida por el propietario](implementation-governance.md#a-documented-corrective-intervention-october-30); [Pruebas de referencia y regresión](verification-and-regression.md#test-against-the-reference).

## C07 — Pensamiento estructurado en decisiones de producto

**Problema.** En agosto de 2026, una clínica nueva podía tener actividad ficticia de demostración, pero ningún registro operativo genuino. Un panel que siempre muestra algo podía inducir a error a profesionales o receptores de informes exportados.

**Alternativas y decisión.** La revisión Six Hats del 14 de agosto separó hechos, percepción del usuario, riesgos, beneficios, alternativas y disposición. La revisión Design Thinking asociada identificó dos tareas distintas: inspeccionar actividad real de clínica y aprender el producto sin datos de pacientes. Se rechazaron la sustitución silenciosa por datos de demostración, los totales mezclados y las páginas separadas redundantes. Se adoptaron la selección explícita entre datos reales y de demostración y la sustitución identificada por datos de demostración.

**Dirección humana y análisis asistido por IA.** Los registros fechados establecen la decisión del proyecto y los análisis estructurados. No acreditan que el propietario escribiera personalmente cada paso analítico. El proceso dirigido por el propietario utilizó alternativas y restricciones resultantes para dirigir implementación. La revisión DataViz del 15 de agosto conectó preguntas analíticas con unidades, origen, moneda, color significativo y coherencia entre pantalla e informe.

**Evidencia y resultado.** Los registros de publicación de septiembre muestran estadísticas y auditoría, y v1.0.3 conserva específicamente la consulta resuelta de estadísticas para exportar. No se afirma que se ejecutaran todas las comprobaciones propuestas en agosto. Una corrección posterior mantuvo explícitamente separados datos reales y de demostración. El resultado es una decisión de producto basada en confianza, no solo un gráfico atractivo.

**Aprendizaje.** El pensamiento estructurado tiene valor de ingeniería cuando sus conclusiones se convierten en requisitos, alternativas rechazadas explícitas y condiciones observables de aceptación.

**Lectura relacionada.** [D24 — significado y origen de analítica](../decisions/product-vision-and-scope.md#d24-design-analytics-around-the-meaning-and-origin-of-data); [Pensamiento estructurado y toma de decisiones](structured-thinking-and-decision-making.md); [Estadísticas financieras](../docs/clinical-finances.md#financial-statistics).

## C02 — Colaboración clínica: distribuir tareas sin confundir responsabilidades

**Problema.** Un profesional responsable puede necesitar asistencia durante una visita. Varios participantes deben poder trabajar sin confundir quién realizó una acción ni tratar una invitación temporal como autoridad irrestricta.

**Decisión.** La decisión de colaboración de sesión de agosto establece al profesional responsable más hasta tres participantes invitados. Una decisión posterior de atribución distingue actuación, guardado, responsabilidad profesional y autorización. El diseño de atribución establece responsabilidades previstas, no prueba de entrega de cada detalle propuesto.

**Trabajo asistido por IA y control.** La implementación posterior añadió actualizaciones clínicas sensibles a revisión y notificaciones pertinentes, con pruebas de ciclo de vida de invitación y registro. Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) describen trabajo paralelo coordinado entre formularios, no coedición sincronizada en tiempo real del mismo formulario.

**Evidencia y límites.** Las pruebas backend y frontend de noviembre de 2026 evaluaron protecciones de edición concurrente; no constituyeron aceptación completa de dos profesionales trabajando juntos. La versión establece el modelo de colaboración de cara al usuario, no garantía de preservar todas las ediciones simultáneas.

**Resultado y aprendizaje.** Definir colaboración por responsabilidades, permisos y modelo observable de interacción antes de tratarla como problema técnico de sincronización.

**Modelo de autoridad más amplio.** El plan de autoridad administrativa y clínica de junio y refinamientos de agosto distinguen membresía permanente de clínica, trabajo administrativo, acceso clínico temporal y responsabilidad profesional. Comprobaciones posteriores abordaron cambios de contexto tras revocación. La implementación de noviembre incluye protecciones que tienen en cuenta la revisión del registro y persistencia síncrona de especialidades con pruebas aisladas de base de datos. Son comprobaciones técnicas acotadas, no certificación multiusuario irrestricta. Consulta [D21 — contexto de clínica y autoridad](../decisions/architecture-decisions.md#d21-separate-clinic-context-from-professional-and-administrative-authority).

**Lectura relacionada.** [D20 — Delegar trabajo de sesión sin confundir responsabilidad profesional](../decisions/clinical-design-decisions.md#d20-delegate-session-work-without-conflating-professional-responsibility); [Edición coordinada](../docs/collaboration.md#coordinated-editing).

## C01 — Información clínica histórica: preservar la consulta, no las preferencias de hoy

**Problema.** Un paciente puede tener varias visitas, y la identidad de clínica, idioma y notación dental pueden cambiar entre ellas. Un PDF histórico no debe reinterpretar el registro anterior.

**Decisión.** El 28–29 de octubre de 2026, el diseño documental histórico estableció como autoridad la notación registrada de consulta y distinguió consentimientos aceptados de vistas previas actuales. El propietario resolvió la regla de notación. La especificación anterior del motor clínico ya establecía la importancia de instantáneas de consulta y atribución documental.

**Trabajo asistido por IA y control.** La intervención concilió rutas de fuente responsables de presentación del odontograma y generación documental, conservó identidad dental canónica y comprobó el uso de la presentación registrada de la consulta seleccionada.

**Evidencia.** La validación local de octubre ejercitó tres escenarios Chromium y examinó un PDF histórico de nueve páginas con la notación prevista. El documento aceptado y contexto registrado se evaluaron separados de información mutable de clínica.

**Resultado y aprendizaje.** La fidelidad histórica es requisito de dominio, no mera preferencia de renderizado. Un valor predeterminado conveniente no debe anular una elección clínica registrada. La evidencia es local y focalizada, no aceptación clínica universal.

**Diseño longitudinal.** La revisión de historia clínica de agosto preguntó qué pertenece al paciente, qué se utilizó en la visita de hoy y qué quedó registrado históricamente. Separó explícitamente estas superficies en vez de combinarlas. El trabajo posterior de revisión de tratamientos y consentimientos preservó versiones distintas en vez de reescribir silenciosamente atención anterior. Esto conecta la corrección de notación de octubre con una evolución más amplia del significado clínico, no una corrección aislada de PDF. Consulta [D22 — atención longitudinal](../decisions/clinical-design-decisions.md#d22-separate-longitudinal-care-from-encounter-evidence).

**Lectura relacionada.** [D05 — Separar identidad dental de presentación](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation); [D06 — Preservar el contexto registrado de documentos clínicos](../decisions/clinical-design-decisions.md#d06-preserve-the-recorded-context-of-clinical-documents); [Comportamiento documental histórico](../docs/documents-and-history.md#historical-fidelity).

## C08 — Investigación diferencial de regresión

**Problema.** Durante las correcciones de pagos de octubre–noviembre de 2026, 19 pruebas clínicas fallidas generaron riesgo de atribuir fallos ajenos al cambio actual.

**Método.** Comparar las mismas comprobaciones fallidas con una revisión anterior, aislar el efecto de cambios en dobles de prueba y datos de prueba, y distinguir incompatibilidad del laboratorio de base de datos del comportamiento de aplicación. No cambiar un contrato de negocio funcional solo para que una prueba pase.

**Dirección humana y trabajo asistido por IA.** Las exigencias permanentes de alcance y no regresión del propietario limitaron la investigación. Los registros documentan comparación con referencia, contracomprobaciones temporales en memoria y pruebas funcionales independientes focalizadas. No identifican al propietario como autor manual de esos experimentos técnicos.

**Evidencia.** Los 19 fallos se reprodujeron antes de la corrección de pagos. En la conciliación del 3 de noviembre, tres comprobaciones originales pasaron y 16 siguieron fallando con sus datos de prueba originales. Una contracomprobación temporal del archivo de pruebas de búsqueda de tratamientos pasó 13 de 13 sin editar sus pruebas almacenadas. Una ejecución separada de integración financiera registró 39 éxitos y dos incompatibilidades de laboratorio. El documento histórico dejó explícitamente pendiente la aceptación clínica completa y mantuvo comprobaciones focalizadas de seguimiento.

**Resultado y aprendizaje.** Una prueba fallida es evidencia que investigar, no automáticamente un defecto nuevo del producto. Comparar referencia, candidata y entorno de prueba evita falsas regresiones y falsas afirmaciones de corrección.

**Lectura relacionada.** [Verificación y regresión](verification-and-regression.md#test-against-the-reference); [C03 — corregir una desviación de alcance de un agente](#c03-correcting-an-agents-scope-deviation).

## C09 — Integridad transaccional y alcance de auditoría controlado

**Problema.** Cancelaciones y eliminaciones clínicas seleccionadas necesitan motivos atribuibles y registros coherentes, incluso si falla una operación de base de datos o compiten dos solicitudes autorizadas.

**Decisión e intervención humana.** El diseño de octubre vinculó la acción clínica cubierta con su entrada de auditoría. El 29 de octubre, el propietario conservó explícitamente el alcance clínico manual útil y rechazó ampliación a operaciones ajenas solo porque un inventario identificaba posibles objetivos.

**Trabajo asistido por IA y verificación.** La implementación ejercitó rollback, cancelación concurrente seleccionada de citas e interacciones localizadas de navegador en entornos aislados. Los hallazgos más amplios permanecieron en solo lectura en vez de convertirse en autorización implícita para modificar más código.

**Evidencia.** El comprobante de octubre informa de 25 comprobaciones aisladas PostgreSQL satisfactorias y seis escenarios Chromium, incluido fallo simulado seguido de reintento. Una conciliación posterior registró 652 pruebas Python satisfactorias sin exclusiones. El comprobante distingue expresamente comprobaciones transaccionales a nivel de funciones auxiliares de cobertura HTTP completa de cada operación clínica.

**Resultado y aprendizaje.** Un diseño de auditoría sólido no promete cobertura universal. Es una invariante precisa para operaciones en alcance, con límites conocidos y autoridad explícita para ampliación.

**Lectura relacionada.** [D23 — coherencia de cambios clínicos y evidencia de auditoría](../decisions/architecture-decisions.md#d23-keep-clinical-changes-and-their-audit-evidence-consistent); [Gobernanza de implementación](implementation-governance.md).

## C05 — Transición de proveedor de pagos: preservar significado de negocio

**Problema.** Cambiar de proveedor de pagos afecta checkout, suscripciones, períodos de acceso y compras históricas. Una migración no está completa solo porque abre el checkout.

**Decisión.** Los requisitos de pagos iniciales establecen una capa comercial común y adaptadores de proveedor. La migración de noviembre preservó el significado de pago verificado, cancelación, períodos pagados y reembolsos al convertirse Paddle en proveedor activo.

**Trabajo asistido por IA y control.** La implementación se comparó con comportamiento comercial existente y comprobó mediante pruebas focalizadas y escenarios Sandbox. Los registros históricos distinguen respuestas reales de proveedor de comportamiento propuesto y recorridos no ejecutados.

**Evidencia.** Una campaña del 23 de noviembre registró 945 pruebas backend, 196 frontend y tres comprobaciones PostgreSQL aisladas satisfactorias. La campaña no repitió todos los recorridos comerciales posibles. Se comprobó disponibilidad del checkout en publicación pública; no se afirma que se probaran todas las compras, renovaciones o reembolsos Live.

**Resultado y aprendizaje.** Diseñar abstracciones alrededor del contrato de negocio en lugar del nombre de proveedor. Preservar evidencia y límites de cada escenario comercial probado.

**Continuidad comercial.** Los registros de publicación distinguen cancelación programada, terminación inmediata y recuperación de período pagado aún válido. La transición se juzgó frente a esos significados de negocio, no solo apariencia del checkout. Los escenarios comerciales históricos no afirman que todos los planes históricos sigan disponibles para compra.

**Lectura relacionada.** [D15 — Diseñar para el cambio de proveedor de pagos](../decisions/commercial-design-decisions.md#d15-design-for-payment-provider-change); [D16 — Preservar significado de período pagado](../decisions/commercial-design-decisions.md#d16-preserve-the-meaning-of-a-paid-period); [Comportamiento de suscripción](../docs/clinic-and-account.md#subscription-and-trial).

## C04 — Procesamiento documental: optimizar la experiencia interactiva, no solo el rendimiento individual

**Problema.** La generación documental y la interacción ordinaria de práctica tienen cargas distintas. Maximizar renderizado simultáneo no es necesariamente la mejor forma de proteger capacidad de respuesta para varias clínicas.

**Decisión.** La intervención autorizada por el propietario del 27 de noviembre evaluó paralelismo de renderizado y conservó procesamiento documental acotado y equitativo. No se adoptaron más paralelismo ni optimizaciones adicionales del generador sin evidencia suficiente.

**Trabajo asistido por IA y control.** La candidata se comparó con implementación anterior en escenarios documentales sintéticos y de carga mixta. Se comprobó contenido y comportamiento de documentos generados, conservando pruebas anteriores no afectadas.

**Evidencia.** En la carga mixta sintética registrada, el percentil 95 del tiempo de respuesta de lecturas ordinarias (P95) disminuyó de aproximadamente 88,4 a 16,0 ms, mientras la finalización del último documento aumentó de unos 643 a 1091 ms. El laboratorio utilizó documentos simplificados y reintentos acelerados de referencia; las cifras son evidencia del mecanismo, no predicciones de latencia en producción.

**Resultado y aprendizaje.** El objetivo era acceso equitativo al trabajo documental y protección de operaciones interactivas. La investigación no acreditó PDF uniformemente más rápidos. Una decisión útil puede aceptar coste medido en una dimensión para proteger un objetivo más importante en otra.

**Arquitectura de cargas más amplia.** El trabajo de publicación de finales de noviembre también separó clases de carga y concilió recuperación operativa y equidad con el contrato interactivo existente. El propietario autorizó adopción progresiva, mientras el registro histórico dejó explícitamente pendiente la certificación completa de capacidad. La comparación PDF es evidencia de un mecanismo particular, no prueba de un máximo de clínicas concurrentes.

**Lectura relacionada.** [D12 — Separar procesamiento documental de interacción clínica ordinaria](../decisions/architecture-decisions.md#d12-separate-document-processing-from-ordinary-clinical-interaction); [Flujo documental](../docs/architecture.md#producing-documents).

## C10 — Entrega controlada a producción

**Problema.** Lanzar un sistema con historia clínica, de membresías y comercial existente exige más que una compilación satisfactoria.

**Decisión y dirección humana.** El propietario autorizó migración controlada y publicación por etapas, preservando registros existentes y documentos persistentes. La entrega a producción se mantuvo separada de aceptación local de implementación. Candidatas posteriores de optimización se desplegaron incrementalmente en vez de cambiar toda la pila por cada mejora de interfaz.

**Trabajo asistido por IA y verificación.** El proceso comparó fuente y artefactos candidatos, verificó migración y preparación de servicios, y comprobó HTTPS público, autenticación y disponibilidad de checkout. El propietario realizó los pasos autorizados de publicación en servidor. El registro distingue comprobaciones de disponibilidad de aceptación de transacciones financieras reales.

**Evidencia y límites.** El registro de publicación v1.0.0 del 4 de diciembre documenta migración sin pérdida de datos, acceso público y comprobaciones de autenticación. El registro de cambios v1.0.3 del 5 de diciembre registra candidatas intermedias y finales de interfaz comprobadas en producción el 4 de diciembre. Son observaciones específicas, no certificación de todas las cargas futuras o todos los recorridos Live de compra y reembolso.

**Resultado y aprendizaje.** Un producto se vuelve operativo mediante entrega controlada, no por una etiqueta de versión. La aceptación debe identificar qué se desplegó, qué se comprobó realmente y qué queda fuera de la evidencia.

**Lectura relacionada.** [Preparación para producción](production-readiness.md); [C06 — navegación en línea](#c06-online-navigation-diagnose-compare-improve-stop).

## C06 — Navegación en línea: diagnosticar, comparar, mejorar, detenerse

**Problema.** Tras la publicación pública del 4 de diciembre, el propietario observó lentitud en la navegación en línea. El desarrollo local no había hecho igualmente evidente el coste acumulado de solicitudes secuenciales y redundantes.

**Intervención humana.** El propietario pidió mejora focalizada sin perturbar flujos clínicos previamente verificados. El éxito significaba mejorar la experiencia real en línea, no cambiar indiscriminadamente toda fuente de demora.

**Trabajo asistido por IA y control.** La investigación v1.0.1 preservó el espacio de paciente durante transiciones de pestañas y coordinó lecturas independientes. El trabajo v1.0.2 reutilizó gráficos de odontograma y mejoró carga inicial. La investigación v1.0.3 eliminó una solicitud temprana innecesaria de preferencias, conservando lecturas actualizadas de información clínica y financiera.

**Comparación controlada.** Con latencia simulada de 300 ms por solicitud, el escenario de respaldo de dentición mixta v1.0.2 cambió así:

| Medida | Referencia v1.0.1 | Candidata v1.0.2 |
| --- | ---: | ---: |
| Disponibilidad inicial del odontograma | 1691 ms | 998 ms |
| Disponibilidad al reabrir | 993 ms | 690 ms |
| Solicitudes lógicas SVG | 54 | 2 |

La geometría del odontograma coincidió en los pares probados. La comparación usó una muestra por escenario, registros sintéticos y compilaciones frontend; no es un benchmark estadístico de producción.

**Observación en producción.** La comprobación de navegador de solo lectura de v1.0.3 desplegada observó ambas aperturas de un odontograma mixto con 52 representaciones dentales y 260 superficies interactivas, conservación del encabezado de paciente en cinco transiciones y ausencia de solicitud temprana de preferencias clínicas al entrar al paciente.

**Decisión de detenerse.** La última candidata eliminó trabajo innecesario, pero no se demostró mejora adicional sostenida de latencia frente a v1.0.2. La investigación conservó lecturas sensibles a actualidad en vez de introducir una caché general no respaldada. El propietario consolidó la versión acumulada como v1.0.3.

**Resultado y aprendizaje.** Optimizar eficazmente incluye saber cuándo no se justifica intervenir más. El resultado más sólido combina mejora medida, preservación del significado clínico y límites explícitos de la afirmación.

**Lectura relacionada.** [D10 — Un lienzo clínico y primitivas visuales reutilizables](../decisions/architecture-decisions.md#d10-one-clinical-canvas-reusable-visual-primitives); [D13 — Mantener actualidad en vez de maximizar aciertos de caché](../decisions/architecture-decisions.md#d13-maintain-freshness-rather-than-maximizing-cache-hits); [D19 — Equilibrar eficiencia y corrección clínica](../decisions/evolution-and-tradeoffs.md#d19-balance-efficiency-with-clinical-correctness); [Metodología de comparación](verification-and-regression.md#test-against-the-reference).

## C11 — Diseño semántico del odontograma

**Problema.** Un odontograma debe comunicar hallazgos clínicos, no solo mostrar marcas gráficas. Un aparato protésico observado en boca tiene significado distinto de un servicio propuesto.

**Decisión y dirección humana.** Los requisitos de marzo separaron identidad dental canónica de notación mostrada. El refinamiento de mayo conservó el contrato existente de geometría e interacción. En noviembre, el propietario eligió tres representaciones protésicas canónicas, permitió soportes naturales o de implante documentados y exigió que añadir un servicio planificado no cambie automáticamente hallazgos observados del odontograma.

**Alternativas y trabajo asistido por IA.** El diseño registrado rechazó inferir soporte clínico a partir de proximidad, eliminar automáticamente hallazgos incompatibles y tratar marcas de odontograma como eventos de facturación. Revisiones estructuradas mediante Six Hats, Design Thinking y Council de perspectivas analíticas se propagaron a requisitos y verificación. La implementación amplió el contrato existente de odontograma y renderizado histórico.

**Evidencia.** La evidencia de noviembre registra 22 pruebas focalizadas de dominio y compatibilidad satisfactorias y un conjunto ampliado de 45 pruebas en la etapa de implementación citada. Otras comprobaciones focalizadas evaluaron selección gráfica y soportes. Son comprobaciones de software, no prueba de exactitud diagnóstica clínica.

**Resultado y aprendizaje.** Un modelo de dominio debe preservar significado clínico entre interacción, persistencia y documentos. Fidelidad visual y corrección semántica son obligaciones distintas.

**Lectura relacionada.** [D05 — identidad dental](../decisions/clinical-design-decisions.md#d05-separate-tooth-identity-from-presentation); [D07 — hallazgos y tratamiento](../decisions/clinical-design-decisions.md#d07-keep-findings-distinct-from-proposed-treatment); [Odontograma](../docs/dental-chart.md).

## Encuentra casos por la pregunta que responden

Para fidelidad histórica, empieza por C01; para trabajo clínico compartido, C02; para los límites de interpretación de un agente, C03; para navegación en línea y cambios medidos, C06. Cada caso conserva sus evidencias y límites originales. La [guía de verificación](verification-and-regression.md) explica cómo interpretar distintos tipos de comprobaciones.
