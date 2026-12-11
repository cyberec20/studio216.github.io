# Decisiones de diseño clínico

## D22 — Separar la atención longitudinal de la evidencia de cada consulta

**Origen del diseño.** Los planes de consulta e historia de junio a agosto diferenciaron tratamiento continuo de una visita completada. El 14 de agosto, el diseño de historia clínica separó explícitamente perfil del paciente, captura de consulta y lectura histórica; decisiones posteriores conservaron versiones de planes de tratamiento y consentimientos.

**Contexto.** La continuidad de atención exige acceso a información anterior, pero la información heredada no demuestra que ocurriera una nueva acción clínica. Cambios posteriores de plan o perfil no deberían alterar silenciosamente registros pasados.

**Alternativas y decisión.** El diseño rechazó una superficie de edición combinada para perfil, consulta y receta. Eligió recuperación explícita, contexto registrado específico de consulta y lectura histórica separada. La progresión del tratamiento y el cierre de visita siguen siendo distintos; un tratamiento revisado tiene su propia identidad histórica.

**Fundamento y compromiso.** El diseño permite continuidad sin convertir la información de hoy en autoridad para ayer. Requiere procedencia y reglas de ciclo de vida explícitas en lugar de sobrescritura simple.

**Verificación y resultado.** Evidencia focalizada de agosto/septiembre confirma separación del contexto de consulta frente a datos mutables de perfil. La versión de noviembre registra revisiones inmutables de tratamiento y consentimiento y contexto documental exacto. Son comportamientos seleccionados, no certificación legal jurisdiccional.

**Lectura relacionada.** [Atención clínica](../docs/clinical-care.md); [Fidelidad histórica](../docs/documents-and-history.md#historical-fidelity); [C01 — Información clínica histórica: preservar la consulta, no las preferencias de hoy](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D20 — Delegar trabajo de sesión sin confundir responsabilidad profesional

**Origen del diseño.** El 5 de agosto de 2026, las invitaciones específicas de consulta sustituyeron una propuesta de delegación general del panel. Una decisión de atribución del 24 de agosto separó al participante actuante de la responsabilidad profesional; las preguntas frecuentes de diciembre (consulta las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) para su redacción actual) confirman el modelo colaborativo de cuatro participantes.

**Contexto.** Un profesional puede necesitar asistencia temporal durante una visita sin cambiar las responsabilidades permanentes del asistente en la clínica.

**Alternativas y decisión.** El diseño dirigido por el propietario sustituyó la delegación general del panel por invitaciones específicas de consulta. Requisitos posteriores de atribución separaron a quien ejecuta una acción de la responsabilidad profesional y autorización asociadas.

**Fundamento.** La colaboración debe tener contexto clínico definido y no borrar identidad ni responsabilidades de participantes.

**Compromiso.** El trabajo paralelo en formularios distintos requiere comunicación clara y gestión de conflictos. El modelo publicado no promete coedición sincronizada del mismo formulario.

**Verificación y resultado.** La versión admite un profesional responsable y hasta tres miembros invitados, sujetos a sus permisos aplicables. Pruebas focalizadas de revisión e invitación respaldan las protecciones evaluadas; no establecen todos los escenarios posibles de atribución o edición concurrente.

**Lectura relacionada.** [Sesiones clínicas compartidas](../docs/collaboration.md#shared-clinical-sessions); [C02 — Colaboración clínica: distribuir tareas sin confundir responsabilidades](../engineering/case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility).

## D06 — Preservar el contexto registrado de documentos clínicos

**Origen del diseño.** El diseño documental clínico exigía fidelidad histórica. Las decisiones del 28–29 de octubre de 2026 aclararon que la notación registrada de consulta y el consentimiento aceptado deben sobrevivir a cambios posteriores de configuración de clínica.

**Contexto.** La identidad visual de clínica, perfiles profesionales e idioma pueden cambiar tras una visita. Renderizar una aceptación anterior con información actual puede distorsionar el registro histórico.

**Alternativas y decisión.** Distinguir vistas previas actuales de artefactos aceptados, y preferencias actuales de clínica del contexto registrado. Preservar información capturada de paciente, clínica, profesional y documento, incluido el consentimiento original aceptado cuando esté disponible.

**Fundamento.** Los cambios administrativos o de presentación posteriores no deberían sustituir silenciosamente el contexto asociado a una decisión o aceptación clínica anterior.

**Compromiso.** La fidelidad histórica requiere conservar información seleccionada y verificar procedencia específica de registro, en lugar de renderizar todo desde el perfil actual.

**Verificación y resultado.** Pruebas dedicadas de notación, linaje de consentimiento y documentos congelados respaldan la implementación. Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) describen consultas cerradas de solo lectura con contexto conservado. Consulta [documentos e historia](../docs/documents-and-history.md).

**Lectura relacionada.** [Fidelidad histórica](../docs/documents-and-history.md#historical-fidelity); [C01 — Información clínica histórica: preservar la consulta, no las preferencias de hoy](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D05 — Separar identidad dental de presentación

**Origen del diseño.** El diseño dental inicial estableció una identidad dental canónica (FDI) con presentación mapeada. El 28 de octubre de 2026, la regla de notación específica de consulta aclaró qué preferencia rige registros históricos.

**Contexto.** Una convención de numeración diferente no debe cambiar qué pieza registró el profesional.

**Alternativas y decisión.** Los requisitos iniciales especifican una identidad canónica FDI con presentación mapeada, en vez de identidades independientes. La decisión posterior establece que los valores predeterminados de clínica inicializan una nueva consulta, pero su notación registrada rige revisión y documentos posteriores. Universal es una presentación de la misma identidad clínica.

**Fundamento.** Un cambio de preferencia no debe reinterpretar un registro clínico histórico.

**Compromiso.** El mapeo y renderizado documental deben coincidir entre vistas activas e históricas, aumentando las exigencias de verificación.

**Verificación y resultado.** La evidencia del 28–29 de octubre incluye una comprobación local autenticada de PDF histórico con notación Universal. Pruebas focalizadas de notación y contexto histórico respaldan el comportamiento evaluado. La interfaz publicada ofrece FDI y Universal. Demuestra el comportamiento probado, no certificación clínica independiente.

**Lectura relacionada.** [Notación y registro dental](../docs/dental-chart.md#charting-model); [C01 — Información clínica histórica: preservar la consulta, no las preferencias de hoy](../engineering/case-studies.md#c01-historical-clinical-information-preserve-the-encounter-not-todays-preferences).

## D25 — Unificar la agenda conservando el control profesional del tiempo

**Origen del diseño.** Las decisiones de agenda del 5–7 de agosto de 2026 compararon explícitamente superficies separadas de calendario y disponibilidad frente a una vista unificada, distinguiendo reglas de agenda de clínica del tiempo protegido de cada profesional.

**Contexto.** El personal administrativo necesita reservar visitas para distintos profesionales sin tratar citas simultáneas de profesionales diferentes como conflictos ni adquirir control irrestricto de sus calendarios.

**Alternativas y decisión.** El propietario eligió una experiencia mensual y diaria unificada con vistas personales y de clínica regidas por permisos. Rechazó tratar bloqueos profesionales estrictos como algo anulable administrativamente. Se eligió calendario común y resumen multiprofesional personalizado frente a dependencia de calendario de recursos de pago.

**Fundamento y compromiso.** El resultado equilibra coordinación y responsabilidad individual. La gestión de conflictos y navegación según alcance son más complejas que un calendario único, pero el usuario puede trabajar en un mismo contexto de agenda.

**Verificación y resultado.** La evidencia de agosto registra comprobaciones focalizadas satisfactorias de calendario y frontend. v0.70 registra reserva delegada, integridad de horarios y actualizaciones en vivo de agenda. La documentación actual describe el flujo publicado sin prometer integraciones ocultas de recordatorios.

**Lectura relacionada.** [Agenda y citas](../docs/scheduling.md); [D21 — Separar el contexto de clínica de la autoridad profesional y administrativa](architecture-decisions.md#d21-separate-clinic-context-from-professional-and-administrative-authority).

## D07 — Mantener los hallazgos separados del tratamiento propuesto

**Origen del diseño.** El modelo clínico inicial distinguió planes de tratamiento, visitas individuales y odontogramas de un momento concreto. El diseño protésico de noviembre conservó esa distinción entre hallazgos protésicos observados y tratamiento propuesto.

**Contexto.** Un plan puede abarcar visitas; una consulta representa una visita; el odontograma registra hallazgos asociados a un momento de atención.

**Decisión.** Mantener planes, consultas y registros de odontograma distintos. La decisión protésica separa expresamente hallazgos protésicos existentes del tratamiento propuesto en el plan. Añadir un servicio no establece un hallazgo clínico, y dibujar un hallazgo no establece una transacción financiera.

**Fundamento.** Hechos observados, tratamiento propuesto y registros financieros responden preguntas diferentes. Sus relaciones no deberían borrar esas distinciones.

**Compromiso.** La aplicación debe conectar información sin inventar hechos clínicos.

**Verificación y resultado.** El trabajo protésico registra pruebas locales de navegador, vista histórica, PDF, geometría y ciclo de vida. Consulta [odontograma](../docs/dental-chart.md) y [finanzas clínicas](../docs/clinical-finances.md).

**Lectura relacionada.** [Hallazgos del odontograma](../docs/dental-chart.md#charting-model); [Planes de tratamiento](../docs/clinical-finances.md#treatment-plans-and-estimates).

## D08 — Capturar juicio profesional sin inventar reglas clínicas

**Origen del diseño.** El 29 de octubre de 2026, el propietario resolvió cómo representar hallazgos descriptivos y mediciones en formularios ortodónticos y pediátricos sin introducir reglas clínicas no aprobadas.

**Alternativas y decisión.** Conservó campos ortodónticos descriptivos y mediciones cuantitativas existentes en vez de incorporar selecciones obligatorias adicionales. Los rangos técnicos de entrada no se trataron como umbrales diagnósticos. El formulario pediátrico también distinguió hallazgo explícitamente conocido de desconocido sin reescribir datos históricos.

**Fundamento.** Una mejora de diseño de formulario no debería convertirse en regla no aprobada de juicio profesional.

**Compromiso.** Los campos estructurados facilitan comparación, mientras los descriptivos conservan matices clínicos; ninguno debe ampliarse mecánicamente.

**Verificación y resultado.** El registro de octubre documenta revisión del propietario de formularios de especialidad activos e históricos y PDF admitidos, además de validación focalizada. No acredita validación clínica independiente de todos los escenarios diagnósticos.

**Lectura relacionada.** [Formularios de especialidad](../docs/clinical-care.md#clinical-forms); [Intervención del propietario en diseño clínico](../engineering/human-led-ai-development.md#evidence-of-human-direction).

## D09 — Recuperar información anterior para una nueva decisión

**Origen del diseño.** El 28 de noviembre de 2026, la intervención de continuidad de recetas estableció recuperación voluntaria de medicamentos y revisión profesional explícita; las preguntas frecuentes de versión del 3 de diciembre (consulta las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) para redacción actual) confirman ese comportamiento.

**Contexto.** Reintroducir medicamentos en seguimientos es repetitivo, pero una receta anterior no constituye automáticamente una nueva indicación.

**Decisión.** Permitir recuperación voluntaria de medicamentos, cantidades e instrucciones de la última receta anterior válida del paciente. El profesional puede editar los elementos y debe revisarlos antes de guardar o generar el nuevo PDF. El registro anterior permanece separado.

**Fundamento y compromiso.** Reducir repetición sin transferir autoridad de una decisión profesional anterior. La revisión explícita forma parte de la asistencia, no es fricción innecesaria.

**Verificación y resultado.** El registro local de aceptación incluye 136 casos backend, 56 frontend y nueve escenarios sintéticos de navegador. Respaldan el comportamiento de recuperación y edición evaluado, no la idoneidad de medicamentos. Las [preguntas frecuentes de recuperación](../docs/faq.md#can-i-retrieve-information-from-an-earlier-visit) describen el requisito de revisión.

**Lectura relacionada.** [Información anterior y revisión de receta](../docs/clinical-care.md#reuse-of-previous-information); [Preguntas frecuentes de recuperación](../docs/faq.md#can-i-retrieve-information-from-an-earlier-visit).

## D26 — Hacer explícito el estado semántico de trabajo clínico sin guardar

**Origen del diseño.** El 3 de agosto de 2026, el propietario dirigió un contrato común de detección semántica de cambios para formularios y odontograma, en vez de depender de comparaciones parciales de campos o de un evento de entrada.

**Contexto.** La edición clínica puede incluir adiciones, eliminaciones y restauraciones de valores anteriores. Un botón o aviso que trate cada clic como cambio o ignore una modificación real sin guardar no puede orientar al profesional de manera fiable.

**Alternativas y decisión.** El diseño eligió comparar con contenido persistido, actualizar la base tras guardar y limpiar el estado cambiado solo al restaurar contenido guardado. Conservó la distinción entre hallazgos gráficos y creación automática de registros de especialidad.

**Fundamento y compromiso.** Identificar correctamente un cambio clínico sin guardar es requisito del dominio. Reutilizar comparaciones semánticas reduce comportamiento inconsistente entre formularios, pero cada formulario necesita su propia cobertura.

**Verificación y resultado.** La decisión de agosto exigió comprobaciones backend, frontend y navegador separadas, y omisiones explícitas cuando faltaban precondiciones. La interfaz publicada conserva guardar/descartar; el registro histórico no establece cobertura exhaustiva de todas las secuencias de edición.

**Lectura relacionada.** [Atención clínica](../docs/clinical-care.md); [Verificación y regresión](../engineering/verification-and-regression.md); [D07 — Mantener los hallazgos separados del tratamiento propuesto](clinical-design-decisions.md#d07-keep-findings-distinct-from-proposed-treatment).

[Atención clínica](../docs/clinical-care.md) · [Casos de estudio de ingeniería](../engineering/case-studies.md)

## De una decisión de diseño a una tarea clínica

Las decisiones anteriores explican por qué un registro histórico conserva su contexto, por qué un hallazgo es distinto de un tratamiento propuesto y por qué delegar tareas no transfiere la responsabilidad profesional. Para orientación práctica consulta [odontograma](../docs/dental-chart.md), [documentos e historial](../docs/documents-and-history.md) y [colaboración](../docs/collaboration.md).
