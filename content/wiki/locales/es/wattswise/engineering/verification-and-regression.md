# Alcance de verificación y regresión

La intención histórica, implementación en fuente, aritmética independiente y comportamiento observado en dispositivos son evidencias distintas. Una corrección registrada en un historial de cambios no equivale a repetir su prueba de aceptación.

| Evidencia | Qué establece |
| --- | --- |
| Plan original y adenda | Alcance previsto y alternativas documentadas |
| Fuente y archivo conciliados | Rutas implementadas, relaciones y lógica de acceso |
| Registro de cambios | Cambios históricos reportados |
| Aritmética independiente | Resultados esperados para ejemplos seleccionados de fórmulas |
| Evidencia de dispositivo y tienda | Comportamiento y disponibilidad reales cuando se obtiene |

Una prueba de potencia especifica qué valor se ancla. Las pruebas entre módulos comparan el estado retenido. Las de caída de tensión especifican unidades; los ejemplos de diagnóstico requieren denominadores válidos.

La prueba básica de widget original no ejercita flujos de cálculo. Durante la revisión del wiki de diciembre de 2026, doce pruebas focalizadas sobre copias de la fuente original pasaron en un entorno Flutter aislado, incluidos ambos modos de desequilibrio, conservación de potencia aparente por el motor, correspondencia de referencia de conductores y un ciclo seleccionado de ida y vuelta del estado JSON. El oráculo aritmético era independiente de la implementación. No se infiere cobertura exhaustiva ni corrección universal. La verificación actual de dispositivos y comercial sigue siendo distinta de la conciliación de fuente. Consulta [calidad y evolución](../docs/quality-and-evolution.md) y [casos de estudio](case-studies.md).

## Interpreta correctamente los ejemplos numéricos

Las doce comprobaciones específicas descritas en [calidad y evolución](../docs/quality-and-evolution.md) se realizaron sobre componentes copiados de la implementación en un entorno de pruebas aislado. Los ejemplos resueltos de las guías prácticas son cálculos aritméticos independientes. Ninguno constituye una prueba integral del dispositivo, facturación, lanzamiento o instalación de campo. Mantén separadas estas categorías de evidencia.
