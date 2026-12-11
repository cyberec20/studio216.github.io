# Decisiones de producto y arquitectura

DentiTrace v1.0.3 · Revisión histórica de decisiones · Diciembre de 2026

El explorador prioriza primero las decisiones de alcance sistémico, seguidas por diseño de producto y elecciones de apoyo. Es un orden editorial retrospectivo, no la secuencia cronológica de decisiones. Los identificadores estables permanecen sin cambios.

Un producto es una serie de elecciones sobre qué significa la información, qué responsabilidades deben agruparse, dónde se justifica complejidad y qué debe permanecer al evolucionar el sistema. Estos registros seleccionados reconstruyen decisiones a partir de requisitos, registros de diseño fechados, implementación y evidencia de validación. Distinguen intención documentada de interpretación retrospectiva. Un requisito no demuestra entrega; una prueba completada no demuestra todos los usos posibles.

| Área de decisión | Pregunta central |
| --- | --- |
| [Visión y alcance del producto](product-vision-and-scope.md) | ¿Por qué construir un espacio dental en vez de una suite administrativa más amplia? |
| [Diseño clínico](clinical-design-decisions.md) | ¿Cómo deben conservar significado la identidad dental, hallazgos y documentos históricos? |
| [Arquitectura e interacción](architecture-decisions.md) | ¿Cómo pueden la reutilización y separación de cargas conservar capacidad de respuesta? |
| [Diseño comercial](commercial-design-decisions.md) | ¿Cómo deben relacionarse acceso de clínica, proveedores de pago y finanzas de pacientes? |
| [Evolución y compromisos](evolution-and-tradeoffs.md) | ¿Cómo cambió la evidencia las hipótesis originales? |

La [sección de ingeniería](../engineering/index.md) explica el proceso asistido por IA bajo dirección humana que sustenta estas elecciones. Los requisitos originales, registros de decisiones y comprobantes de pruebas son privados. Cada origen de diseño resume la proposición histórica pertinente en lenguaje claro; los enlaces relacionados llevan a la explicación o caso público correspondiente, no a la evidencia privada original. Se conservan fechas y alcance de verificación para distinguir decisiones documentadas, interpretaciones retrospectivas y resultados observados.

[Volver al wiki del proyecto](../index.md)

## Lee las decisiones según el problema que resuelven

Para continuidad documental, nomenclatura y responsabilidad profesional, consulta las [decisiones de diseño clínico](clinical-design-decisions.md). Para límites entre espacios de trabajo y relaciones entre componentes, consulta las [decisiones de arquitectura](architecture-decisions.md). Para acceso y separación de proveedores de pago, consulta las [decisiones de diseño comercial](commercial-design-decisions.md). La lista priorizada conserva sus identificadores y fundamentos.
