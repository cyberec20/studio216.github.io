# Calidad de ingeniería y evolución de versiones

El wiki se basa en la fuente conciliada de la versión 1.0.5 build 7. Los planes históricos establecen intención, no disponibilidad de funciones.

| Período | Evolución documentada |
| --- | --- |
| Octubre de 2025 | Planificación consolidada y separación de la lógica de cálculo de la interfaz |
| Octubre–noviembre de 2025 | Estado compartido, anclas de potencia, ampliación de módulos y ajustes de interacción |
| Noviembre de 2025 | Persistencia local, intercambio de proyectos, acceso condicionado y preparación de publicación |
| Diciembre de 2025 | Integración registrada de medición de la aplicación |
| Julio de 2026 | Modernización de dependencias y facturación Android en versión 1.0.5 build 7 |

## Límites de la evidencia

El archivo revisado y el código fuente local coinciden en los archivos de aplicación inspeccionados. La prueba de widget original es una comprobación básica de arranque, no una suite de regresión funcional; los ejemplos numéricos son ilustraciones aritméticas independientes, no capturas de dispositivos.

En la revisión del wiki de diciembre de 2026 se ejecutaron doce pruebas focalizadas sobre copias del motor Dart original, la referencia de conductores y el modelo de estado compartido en un entorno Flutter aislado. Las doce pasaron: potencia y anclaje, caída de tensión, triángulos de factor de potencia, cortocircuito, ocupación de ductos, energía, relaciones de aislamiento, desequilibrio en ambos modos, correspondencia de conductores y restauración seleccionada de estado JSON. Estas pruebas de componentes no acreditan todo el comportamiento de interfaz, acceso o dispositivo.

Esta revisión no certifica la distribución actual en la tienda, las compras reales, todas las interacciones en dispositivos ni los casos límite exhaustivos. Consulta [verificación](../engineering/verification-and-regression.md) y [casos de estudio](../engineering/case-studies.md).
