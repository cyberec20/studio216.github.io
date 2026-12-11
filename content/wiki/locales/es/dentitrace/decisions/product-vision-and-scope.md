# Visión y alcance del producto

## D24 — Diseñar analítica alrededor del significado y origen de los datos

**Origen del diseño.** Las revisiones estructuradas de auditoría y estadísticas del 14–15 de agosto evaluaron explícitamente información real frente a demostración, actividad clínica frente a recaudación financiera, límites de moneda e interpretación visual.

**Contexto.** Un panel útil no debe implicar que los casos ficticios sean actividad real, que monedas distintas sean sumables o que un tratamiento mencionado en dos lugares equivalga a dos tratamientos.

**Alternativas y decisión.** Las revisiones registradas de Six Hats y Design Thinking rechazaron el respaldo silencioso y totales mezclados. Eligieron origen real/demo explícito, respaldo de demostración visible, interpretación separada de moneda y visualizaciones organizadas alrededor de preguntas analíticas. El diseño financiero distinguió recaudación registrada de actividad clínica y contabilidad fiscal.

**Fundamento y compromiso.** Una vista de datos reales vacía puede ser menos llamativa visualmente, pero es más fiable. Sigue disponible una demostración útil sin cambiar el significado de la vista operativa. Las decisiones añaden restricciones de filtrado, exportación y presentación.

**Verificación y resultado.** La versión de estadísticas y auditoría de septiembre incorporó las superficies visibles; v1.0.3 alinea la exportación PDF de estadísticas con la consulta resuelta mostrada. El conjunto de revisión también contiene obligaciones de regresión más amplias no verificadas; la evidencia no certifica todos los agregados posibles.

**Lectura relacionada.** [Estadísticas financieras](../docs/clinical-finances.md#financial-statistics); [C07 — Pensamiento estructurado en decisiones de producto](../engineering/case-studies.md#c07-structured-thinking-in-product-decision-making).

## D01 — Reutilizar la plataforma y especializar el motor clínico

**Origen del diseño.** Las especificaciones originales de producto y SaaS reutilizable eligieron una base de plataforma establecida para un nuevo dominio dental. Fijaron un objetivo de publicación profesional con flujos clínicos específicos.

**Contexto.** DentiTrace comenzó con la oportunidad de reutilizar capacidades y aprendizajes de plataforma de DiffDocs, un SaaS anterior de Studios216. El nuevo producto exigía un dominio de negocio dental distinto.

**Alternativas y decisión.** Los requisitos eligieron explícitamente reutilizar una base SaaS establecida con un motor dental especializado. Una plataforma totalmente nueva es una alternativa retrospectiva concebible, pero no se ha establecido una evaluación histórica comparativa.

**Fundamento.** El objetivo era una publicación profesional con trazabilidad e interacción moderna, no un prototipo mínimo. La reutilización permitió enfocar esfuerzo de ingeniería en información clínica y flujos en lugar de reproducir todas las responsabilidades comunes de plataforma.

**Compromiso.** Las abstracciones heredadas requieren revisión: reutilizar no justifica conservar comportamiento de negocio ajeno. Requisitos y criterios de aceptación clínicos deben ser específicos de odontología.

**Verificación y resultado.** La aplicación actual es un producto dental distinto con flujos de paciente, consulta, odontograma, especialidades, finanzas y agenda. La primera publicación se registra el 4 de diciembre de 2026. Consulta [descripción del producto](../docs/product-overview.md).

**Lectura relacionada.** [Propósito del producto](../docs/product-overview.md#purpose); [Arquitectura publicada](../docs/architecture.md#main-components).

## D02 — Definir alcance alrededor del trabajo profesional

**Origen del diseño.** El alcance inicial se centró en registrar hallazgos dentales, documentos clínicos, presupuestos y recibos internos; inventario y contabilidad fiscal específica por país quedaron explícitamente fuera.

**Contexto.** La visión inicial enfatiza registrar y revisar hallazgos rápidamente con una interfaz visual y documentos clínicos utilizables.

**Decisión.** Distinguir presupuestos de tratamientos y recibos internos de facturación fiscal específica por país. Inventario y contabilidad tributaria por país quedaron explícitamente fuera del alcance inicial. El producto elegido es un espacio clínico con seguimiento financiero, no una suite general de contabilidad empresarial.

**Fundamento y compromiso.** Los requisitos establecen el límite directamente. Reducir complejidad normativa y administrativa es una interpretación retrospectiva de dicho límite, no un estudio cuantitativo registrado. Las clínicas conservan responsabilidad sobre sus procesos fiscales apropiados.

**Verificación y resultado.** El flujo financiero clínico actual admite presupuestos, pagos y recibos internos. Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) describen ese alcance. Ni el requisito ni la versión acreditan implementación de toda capacidad propuesta inicialmente.

**Lectura relacionada.** [Presupuestos de tratamiento](../docs/clinical-finances.md#treatment-plans-and-estimates); [Finanzas clínicas y de suscripción](../docs/clinical-finances.md#distinct-financial-contexts).

## D03 — Permitir al propietario explorar sin introducir información real

**Origen del diseño.** El diseño inicial de incorporación pidió casos clínicos ficticios eliminables, separados de información real de pacientes. La orientación posterior del motor clínico conservó atribución profesional en sus registros históricos.

**Contexto.** Un espacio vacío exige crear varios registros relacionados antes de comprender cómo progresa una visita.

**Decisión.** Proporcionar un conjunto preparado y eliminable de datos clínicos ficticios, separado de información real de clínica. La orientación posterior del motor conserva explícitamente la atribución profesional histórica de los registros de demostración.

**Fundamento.** Permitir exploración significativa de flujos conectados sin requerir información real de pacientes para aprender.

**Compromiso.** Los datos demo introducen responsabilidades de ciclo de vida y separación. Eliminarlos debe distinguir registros ficticios de los propios de la clínica.

**Verificación y resultado.** Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) y la interfaz describen carga controlada por propietario y eliminación con vista previa y confirmación. Esto respalda el flujo de usuario, no una tasa medida de conversión de incorporación.

**Lectura relacionada.** [Explora con casos ficticios](../docs/getting-started.md#explore-with-fictional-cases).

## D04 — Tratar objetivos de usabilidad como metas de diseño

**Origen del diseño.** Las especificaciones iniciales de producto e interacción fijaron metas de registro dental eficiente, menos interacciones, uso multilingüe y adopción del producto. Metas y resultados medidos son distintos.

Los requisitos dentales y UX originales expresan aspiraciones de registro rápido, menos interacciones y operación multilingüe. También definen metas de activación y retención. Eran objetivos históricos, no logros medidos.

La experiencia publicada en inglés, español y portugués y el odontograma interactivo son resultados concretos. Las metas numéricas de adopción, retención, número universal de clics y tiempo de registro no se afirman sin medición apropiada.

Consulta [arquitectura e interacción](architecture-decisions.md).

**Lectura relacionada.** [Funcionalidad publicada](../docs/product-overview.md#functional-scope); [D10 — Un lienzo clínico y primitivas visuales reutilizables](architecture-decisions.md#d10-one-clinical-canvas-reusable-visual-primitives); [C06 — Navegación en línea: diagnosticar, comparar, mejorar, detenerse](../engineering/case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).
