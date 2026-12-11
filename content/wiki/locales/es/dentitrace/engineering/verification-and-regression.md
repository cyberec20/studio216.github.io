# Verificación y regresión

## La evidencia no es intercambiable

El proyecto separa distintas clases de prueba. Leer código establece lo que la implementación pretende hacer. Pruebas unitarias evalúan reglas focalizadas. Pruebas de integración evalúan interacciones con otros componentes. Pruebas de navegador evalúan comportamiento real de cara al usuario. Comparaciones documentales evalúan contenido y geometría renderizados. Observaciones de producción establecen comportamiento desplegado seleccionado bajo condiciones reales.

Ninguna categoría sustituye a las demás.

| Tipo de evidencia | Pregunta que puede responder |
| --- | --- |
| Comparación de fuente y cambios | ¿La intervención alteró el componente previsto y preservó fuente ajena? |
| Prueba unitaria o de contrato | ¿Se comporta la regla seleccionada según lo especificado con las entradas evaluadas? |
| Prueba de integración | ¿Cooperan los componentes seleccionados con persistencia o límites de servicios realistas? |
| Comparación controlada de navegador | ¿Difiere el comportamiento visible entre referencia y candidata bajo condiciones definidas? |
| Inspección visual humana | ¿Son aceptables para el propietario los formularios y documentos revisados? |
| Comprobación puntual de producción | ¿Está ejecutándose el artefacto publicado y se comporta el flujo observado como se esperaba? |

## Probar frente a la referencia

El trabajo de navegación del 4 de diciembre utilizó paquetes frontend compilados de referencia y candidata bajo las mismas condiciones de datos sintéticos y demora de solicitudes. Las pruebas midieron comportamiento seleccionado, incluida preservación de geometría del odontograma y número de solicitudes repetidas. La comparación y sus límites aparecen en [C06 — navegación en línea](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

Una regresión implica deterioro de un comportamiento previamente admitido. Una prueba fallida no demuestra automáticamente que el cambio actual la causó. Los registros de diciembre incluyen casos donde se reprodujo el mismo fallo en referencia. Se clasificaron por separado de fallos específicos de candidata, en lugar de ocultarlos o contarlos como nuevos éxitos.

La distinción opuesta también importa: una nueva prueba de requisito más exigente puede fallar en la base anterior porque la mejora aún no existía. Ese fallo no es necesariamente defecto de la versión anterior.

## Preservar alcance de un resultado

La validación comercial de noviembre de 2026 registró suites unitarias y frontend satisfactorias, comprobaciones aisladas de base de datos y evidencia Sandbox ([C05 — transición de proveedor de pagos](case-studies.md#c05-payment-provider-transition-preserve-business-meaning)). También distinguió recorridos de proveedor no ejecutados de los verificados. Los experimentos documentales informaron comportamiento favorable para algunas mediciones y desfavorable para otras ([C04 — compromisos de procesamiento documental](case-studies.md#c04-document-processing-optimize-the-interactive-experience-not-only-individual-throughput)).

Estos registros muestran por qué conteos de pruebas y un único benchmark satisfactorio no pueden presentarse como prueba universal. Las ejecuciones repetidas pueden solaparse, y resultados sintéticos no pueden reetiquetarse como mediciones de producción.

## Aceptación e independencia

La verificación debe cuestionar la implementación mediante comportamiento observable, comparaciones y contratos existentes. Cuando no intervino un revisor humano separado o especialista independiente, la evidencia no debe describirse como auditoría independiente de terceros.

El proyecto utiliza aceptación automatizada y humana donde corresponde. No afirma certificación clínica, de accesibilidad, seguridad o rendimiento solo porque pasen pruebas focalizadas o validadores internos.

Consulta [preparación para producción](production-readiness.md) y [casos de estudio](case-studies.md).

## Qué puede demostrar cada tipo de evidencia

Una prueba de contrato comprueba un comportamiento definido con determinadas entradas. Una comprobación en navegador observa una interacción concreta. Una comparación documental comprueba el contenido y la presentación previstos de un artefacto seleccionado. Una observación en producción corresponde a una versión desplegada, un recorrido y unas condiciones particulares. No sustituyas una evidencia por otra ni deduzcas una garantía exhaustiva de una sola prueba aprobada.
