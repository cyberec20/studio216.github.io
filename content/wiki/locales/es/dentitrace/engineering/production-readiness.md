# Preparación para producción y publicación controlada

Código fuente funcional, aplicación compilada, candidata aceptada y versión en ejecución en producción son estados separados. Una construcción local satisfactoria no demuestra por sí sola que el sistema desplegado corresponda a esa construcción.

## Disciplina de publicación

El proyecto separa preparación de autorización. Una candidata se asocia con un estado específico de fuente e identidad de compilación. El registro de cambios describe comportamiento previsto y límites de verificación. El despliegue es una acción operativa autorizada por separado, seguida de verificación de servicios reales en ejecución.

El propietario conserva control sobre autorización de publicación. El trabajo asistido por IA prepara cambios, compara artefactos, ejecuta verificación permitida y produce instrucciones de despliegue; no equivale a decidir publicar el producto.

## Diciembre de 2026: de la primera publicación a v1.0.3

DentiTrace estuvo disponible públicamente por primera vez el 4 de diciembre de 2026. El registro de publicación distingue migración de aplicación y comprobaciones de disponibilidad pública de compilaciones posteriores de optimización frontend.

El propietario informó que navegar por internet se sentía lento. La investigación de la experiencia desplegada y comparaciones controladas de navegador respaldaron una secuencia de revisiones focalizadas de frontend. En lugar de sustituir todo el sistema o aumentar recursos de servidor, el trabajo mantuvo contratos de backend y persistencia clínica y se concentró en el comportamiento frontend observado.

El propietario desplegó las candidatas frontend preparadas y proporcionó resultados de verificación operativa. Después, comprobaciones de navegador de solo lectura observaron recorridos seleccionados en la aplicación desplegada. La versión final de fuente se consolidó el 5 de diciembre como v1.0.3. Consulta [C06 — navegación en línea y comparación de versiones](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## ¿Qué se verifica tras una publicación?

- La versión en ejecución corresponde a la candidata prevista.
- La preparación de aplicación y servicios de apoyo permanece satisfactoria en las comprobaciones observadas.
- El comportamiento modificado de cara al usuario está presente en el frontend publicado.
- Se preservan servicios ajenos y comportamiento previamente aceptado donde la evidencia respalda esa conclusión.
- Se identifican limitaciones restantes en lugar de convertirlas en aceptación general.

## La evidencia de publicación es acotada

El lanzamiento y las observaciones posteriores de solo lectura establecen disponibilidad pública y comportamiento operativo seleccionado. No establecen aceptación exhaustiva de cada flujo autenticado, todos los eventos de pago posibles ni capacidad sostenida de producción bajo carga máxima.

La distinción protege la credibilidad del registro de ingeniería. Un proceso fiable informa qué se estableció realmente, qué no se midió y qué decisiones siguen bajo control humano.

Consulta [evolución de versiones](../docs/quality-and-evolution.md) y [casos de estudio](case-studies.md).
