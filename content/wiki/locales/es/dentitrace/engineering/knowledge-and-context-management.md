# Gestión de conocimiento y contexto

## Por qué el contexto es un activo de ingeniería

Un proyecto duradero contiene más que archivos de fuente. Requisitos, alternativas rechazadas, decisiones registradas, interfaces, resultados de pruebas, artefactos de despliegue y correcciones anteriores determinan el significado de un cambio propuesto. Un asistente que solo ve un fragmento local puede producir una respuesta técnicamente plausible que entra en conflicto con otra parte del sistema.

El método utiliza formas complementarias de recuperar ese contexto. Los requisitos originales y registros de decisiones explican intención; la inspección de fuente establece implementación actual; los registros de pruebas y versiones establecen resultado evaluado.

## Un modelo complementario de recuperación

Registros posteriores de DentiTrace documentan explícitamente un flujo Knowledge Accordion que combina Graphify, Codebase Memory y CocoIndex. Las herramientas proporcionan distintas vistas: relaciones entre componentes, navegación estructurada del código y recuperación semántica focalizada. Ayudan a recuperar dependencias y decisiones pertinentes sin depender exclusivamente de memoria conversacional.

Los trabajos de noviembre sobre colaboración, transición de proveedor de pagos y procesamiento documental registran el uso de estas herramientas (consulta [colaboración clínica](case-studies.md#c02-clinical-collaboration-divide-tasks-without-conflating-responsibility), [transición de proveedor de pagos](case-studies.md#c05-payment-provider-transition-preserve-business-meaning) y [procesamiento documental](case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput)). El protocolo QA de marzo antecede esa combinación registrada. Por ello, el conjunto actual de herramientas no se atribuye a todas las etapas.

## De la recuperación al juicio de ingeniería

Una relación recuperada es una pista, no prueba de comportamiento en ejecución. El proceso contrasta fuente pertinente, consumidores, requisitos y pruebas. Los planes históricos deben conciliarse con la versión antes de utilizarse como autoridad actual.

Para un cambio documental clínico, el contexto pertinente puede incluir significado histórico de la consulta, interfaz que solicita el documento, comportamiento compartido de renderizado y pruebas documentales existentes. Para un cambio de navegación, puede incluir espacio del paciente, permisos clínicos, lecturas relacionadas y consecuencias de actualizar o conservar información.

El trabajo de formularios de especialidad de octubre ilustra esta distinción (consulta [D08 — juicio profesional](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)). Un control de navegación compartido afectaba varias vistas, por lo que la investigación consideró esos consumidores antes de cambiar el comportamiento de teclado y verificó después la interfaz real.

## Continuidad y límites

Los registros de trabajo completado e identidad de artefactos permiten a una intervención posterior recuperar el estado exacto de referencia en lugar de repetir a ciegas una investigación. Es especialmente útil al interrumpirse una conversación o sesión de implementación.

Los índices de conocimiento son ayudas de investigación. Pueden contener entradas obsoletas, omitir relaciones o producir resultados incompletos. Actualizar un índice no demuestra corrección. Una decisión material aún debe fundamentarse en requisitos autorizados, fuente actual y verificación apropiada.

Consulta [ingeniería guiada por especificaciones](specification-driven-engineering.md) y [verificación y regresión](verification-and-regression.md).
