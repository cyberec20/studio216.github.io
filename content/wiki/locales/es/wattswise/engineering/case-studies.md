# Casos de estudio: ingeniería eléctrica bajo dirección humana

Los casos se ordenan por relevancia profesional, no por identificador ni fecha. Cada uno describe un problema de ingeniería concreto, la decisión tomada y la evidencia disponible. Se distinguen resultados históricos reportados de observaciones verificadas.

## C03 — Preservar el contexto eléctrico entre módulos

**Problema.** El registro del 21 de noviembre de 2025 informa de deriva de potencia aparente tras cambiar la tensión en Cortocircuito y de eficiencia mecánica residual que afectaba al contexto eléctrico.

**Decisión.** Conservar el ancla de potencia aparente y restablecer la eficiencia en ediciones eléctricas pertinentes de módulos satélite.

**Evidencia.** Los proveedores de cortocircuito, caída de tensión y factor de potencia contienen estas rutas. Una nueva prueba aislada confirmó que el motor de cálculo original conserva una entrada exacta de potencia aparente al derivar corriente. Esta prueba focalizada no acredita la interacción completa entre pantallas ni el restablecimiento de eficiencia en un dispositivo.

**Aprendizaje.** El estado compartido necesita reglas sobre precisión y significado físico. Por ejemplo, la comprobación aislada del motor conservó exactamente 123,456789 kVA al derivar corriente con una nueva tensión. Esto acredita la relación del motor, no el flujo completo de navegación. Consulta [D05 — Preservar valores compartidos exactos entre módulos](../decisions/calculation-architecture.md#d05-preserve-exact-shared-values-across-module-transitions).

## C02 — Diseñar cálculos bidireccionales de potencia

**Problema.** Potencia, corriente y factor de potencia son interdependientes.

**Decisión.** Los registros de octubre de 2025 y las reglas del proyecto definen anclas retenidas y objetivos explícitos de cálculo. Las revisiones históricas abordaron el comportamiento de edición y la diferencia entre entrada vacía y cero numérico.

**Evidencia y resultado.** El proveedor despacha objetivos explícitos tras un intervalo de estabilización (debounce). El analizador actual utiliza cero como valor de respaldo, por lo que el diseño histórico de campo vacío no constituye una garantía universal actual.

**Aprendizaje.** El significado de una edición forma parte de un modelo de cálculo reactivo. En un circuito trifásico equilibrado con eficiencia unitaria, 400 V entre líneas, 10 A y factor de potencia 0,8 producen aproximadamente 6,93 kVA, 5,54 kW y 4,16 kVAR. Una edición de tensión conserva en cambio potencia aparente y resuelve corriente. Consulta el [modelo de potencia y corriente](../docs/power-and-current.md#model-and-illustrative-example) y [D04 — Usar anclas de cálculo en lugar de un solucionador circular sin restricciones](../decisions/calculation-architecture.md#d04-use-calculation-anchors-rather-than-an-unrestricted-circular-solver).

## C04 — Disciplina de alcance en un producto de ingeniería

**Problema.** El plan maestro contemplaba una suite más amplia, incluidos cálculos de motores y otros.

**Decisión.** La adenda pospone el dimensionamiento integral de conductores y prioriza una herramienta de referencia. El caso histórico registra una priorización más amplia de las herramientas centrales.

**Resultado.** La pantalla de inicio de referencia contiene nueve pantallas de cálculo. Las funciones más amplias propuestas no se anuncian como entregadas. Consulta [D02 — Priorizar cálculos recurrentes sobre automatización integral del diseño](../decisions/product-vision-and-scope.md#d02-prioritize-recurring-calculations-over-comprehensive-design-automation).

**Aprendizaje.** Reducir el alcance puede preservar un producto coherente.

## C05 — El hito de desarrollo de 216 horas

**Contexto.** Los documentos de caso del 20–21 de noviembre de 2025 registran 216 horas de trabajo activo.

**Trabajo bajo dirección humana.** El proceso documentado incluye definir reglas de ingeniería, refinar alcance y elegir arquitectura con implementación asistida por IA.

**Límite de evidencia.** El artículo público define el hito como primer envío a revisión en Google Play. Las cifras de esfuerzo convencional, coste evitado y valoración del activo de los estudios originales eran estimaciones, no contrafactuales medidos.

**Aprendizaje.** Un hito ilustra un proceso sin convertirse en referencia universal de productividad. Consulta el [relato público](https://studios216.com/articles/es/de-excel-a-wattswise-en-216-horas/).

## C01 — De hojas de cálculo a cálculos conectados

**Problema.** Los cálculos repetidos exigían localizar la hoja correcta y trasladar valores.

**Decisión.** El responsable del dominio orientó el producto a reducir la reintroducción de datos, no a sustituir todas las hojas de cálculo. El plan planteaba cálculos persistentes e interconectados.

**Evidencia y resultado.** La pantalla inicial de referencia ofrece nueve herramientas y los proveedores relacionados comparten contexto eléctrico. No se acredita un ahorro medido de tiempo de tarea.

**Aprendizaje.** Una calculadora puede resolver la ecuación correcta y aun así generar fricción en el flujo de trabajo. Consulta [D01 — Sustituir la transferencia repetida de datos por un contexto de cálculo conectado](../decisions/product-vision-and-scope.md#d01-replace-repeated-data-transfer-with-a-connected-calculation-context).

## C06 — De calculadora local a aplicación comercial mantenida

**Problema.** Un motor de cálculo por sí solo no proporciona persistencia, acceso condicionado ni compatibilidad continua con la plataforma.

**Decisiones.** Los planes de módulo y registros de versiones describen estado local, archivos de proyecto y acceso. Las notas de julio de 2026 registran modernización de facturación Android y SDK.

**Evidencia y resultado.** La fuente y el archivo contienen estas capacidades; la ejecución comercial y distribución en tienda siguen siendo cuestiones de verificación externa.

**Aprendizaje.** La preparación del producto va más allá de la corrección matemática. Consulta [D09 — Conservar el contexto local y hacer explícito el intercambio de proyectos](../decisions/commercial-design-decisions.md#d09-retain-local-context-and-make-project-exchange-explicit) y [D11 — Preservar el modelo de ingeniería al modernizar dependencias](../decisions/evolution-and-tradeoffs.md#d11-preserve-the-engineering-model-while-modernizing-dependencies).

## Encuentra casos por la pregunta que responden

C01 explica el paso de hojas de cálculo a un flujo conectado; C02 explica el cálculo bidireccional; C03, la preservación del contexto eléctrico compartido; y C05 describe el hito histórico de 216 horas. Consulta [verificación y regresión](verification-and-regression.md) para conocer los límites de las comprobaciones registradas.
