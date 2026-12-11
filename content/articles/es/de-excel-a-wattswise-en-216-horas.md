# De Excel a WattsWise en 216 horas: lo que la IA aceleró y lo que exigió ingeniería

**Una aplicación puede empezar con una necesidad muy pequeña: dejar de repetir el mismo cálculo.** En este caso, el proyecto terminó abarcando algo más ambicioso: conectar herramientas de ingeniería eléctrica, aprovechar la IA para desarrollar software y mantener las decisiones técnicas bajo responsabilidad humana. Entre el primer boceto y el envío de la versión 1.0.0 a revisión en Google Play registré **216 horas de trabajo activo**.

La historia de WattsWise empieza antes de la programación. Comienza en esos cálculos que se repiten en el día a día de un ingeniero eléctrico: corriente, potencia, factor de potencia. Podía recurrir a plantillas de Excel, descargadas de internet o desarrolladas a lo largo de mi vida profesional, pero utilizarlas implicaba localizar el archivo, abrirlo y encontrar la pestaña adecuada. Además, no siempre estaban interrelacionadas. Con la experiencia, muchas veces resultaba más rápido introducir directamente la fórmula en Excel; otras, bastaba con abrir la calculadora de la computadora. Resolvía así la necesidad del momento, aunque no siempre conservaba un registro del cálculo que pudiera aprovechar después.

Una calculadora en línea parecía la salida más sencilla, pero su utilidad dependía de algo concreto: que sus entradas coincidieran con el problema. Si impone tensiones, convenciones o un recorrido que no encaja con el trabajo real, el problema deja de ser la fórmula: aparece en la distancia entre el cálculo y su contexto. De esa incomodidad nació una pregunta más interesante que «¿cómo automatizar esta operación?». **¿Y si los cálculos habituales compartieran parámetros, conservaran el contexto y evitaran volver a introducir los mismos datos?**

## El verdadero problema no estaba en Excel

Excel sigue siendo extraordinariamente útil para un ingeniero; WattsWise no surgió para sustituir todas las hojas de cálculo, sino para resolver una situación más específica. En una jornada de trabajo, ajustar la potencia de una carga puede obligar a recalcular la corriente y revisar posteriormente la caída de tensión o la corrección del factor de potencia. Si cada herramienta funciona como una isla, una modificación pequeña termina multiplicándose en tareas manuales, copias de valores y oportunidades de error. La corriente calculada, por ejemplo, puede servir de entrada para revisar la caída de tensión.

El objetivo fue diseñar un conjunto de calculadoras interconectadas que permitieran aprovechar los datos de una operación en la siguiente, conservando la libertad de modificar los parámetros cuando las condiciones del trabajo lo exigieran.

**La herramienta debía adaptarse al problema de ingeniería, no el problema a la herramienta.** Tensiones, frecuencias y unidades debían poder ajustarse a las necesidades de cada cálculo, mientras el profesional mantenía el control sobre las hipótesis, los criterios de diseño y las normas IEC o los requisitos del NEC, según corresponda.

## La IA ayudó a escribir el software; no podía decidir qué debía ser correcto

Conocía el dominio eléctrico: podía definir las relaciones matemáticas, las reglas de negocio y los casos en que una respuesta dejaría de ser útil. El reto era trasladar ese conocimiento a una interfaz y una arquitectura de software, sin organizar desde el primer día un equipo tradicional de desarrollo.

La IA facilitó traducir las relaciones matemáticas y las reglas de negocio a código Flutter y a una interfaz funcional. Organicé el trabajo en dos funciones complementarias: un **ejecutor**, que implementaba dentro de los límites establecidos, y un **auditor**, que revisaba los resultados. Las discrepancias regresaban al ejecutor para su corrección; la decisión de aceptación seguía siendo humana. El valor de la revisión dependía también de las hipótesis compartidas: si eran incorrectas, ambos agentes podían llegar a la misma respuesta equivocada.

Un resultado puede compilar y responder a la pregunta equivocada si parte de una hipótesis eléctrica incorrecta. Al diseñar la interacción entre magnitudes, había que decidir cuál conservar y cuál recalcular. En el módulo de potencia, si cambia la tensión y se conserva la configuración de fases, [la regla elegida en WattsWise](/wiki/es/wattswise/decisions/calculation-architecture.html#d04-use-calculation-anchors-rather-than-an-unrestricted-circular-solver) mantiene la potencia aparente y recalcula la corriente. La ecuación relaciona ambas magnitudes; el criterio de ingeniería determina cuál actúa como ancla. Una pantalla podría mostrar la corriente correcta y la siguiente recibir el valor anterior.

Por eso, la pregunta decisiva no era si el agente había terminado de programar, sino **qué evidencia permitía aceptar el comportamiento obtenido**. Esta necesidad de establecer criterios verificables explica por qué [la IA obliga a hacer más explícita la ingeniería](/articles/es/la-ia-no-elimina-la-ingenieria/).

Las [pruebas unitarias, de componentes y de integración de Flutter](https://docs.flutter.dev/testing/overview) permiten examinar ese mismo problema desde tres perspectivas: una prueba unitaria podría comprobar que la potencia aparente se conserva y la corriente se recalcula; una de componentes, cómo responde la interfaz al modificar la tensión; y una de integración, si el módulo siguiente recibe la corriente actualizada.

**Verificar una fórmula y verificar el recorrido de su resultado son dos responsabilidades complementarias.**

## Una arquitectura necesita memoria, no solo conversaciones

Cuantos más módulos aparecían, más importante era que una corrección se conservara más allá de la pantalla donde se descubría. Las fórmulas, las unidades y las reglas para compartir datos tenían que convertirse en decisiones explícitas que sobrevivieran al siguiente cambio. Un número compartido debe conservar su unidad: pasar un valor sin distinguir W de kW no conserva el contexto.

El esquema ejecutor–auditor ayudaba a identificar errores, pero una ambigüedad sin resolver podía volver en cada revisión. Resolverla en su origen permitía aprovechar ese aprendizaje en las implementaciones siguientes.

Por eso, el aprendizaje más duradero fue [priorizar mejores especificaciones antes que multiplicar agentes](/articles/es/mas-agentes-o-mejores-especificaciones/): conservar requisitos, convenciones, restricciones, criterios de aceptación y resultados de las revisiones. Así, las decisiones importantes sobreviven a cada transferencia de contexto.

La relación entre conocimiento y capacidad de ejecución también aparece en el [informe DORA de 2025 sobre desarrollo de software asistido por IA](https://dora.dev/research/2025/dora-report/), que describe la inteligencia artificial como un amplificador de las fortalezas y debilidades existentes en una organización.

Una decisión técnica bien definida puede reutilizarse en sucesivas implementaciones; una ambigüedad también puede propagarse. **Cuanto mayor es la capacidad de ejecución, más importante resulta la calidad del conocimiento que la orienta.**

## ¿Qué significan realmente las 216 horas?

El registro comenzó con el primer boceto conceptual y terminó cuando se envió **WattsWise 1.0.0 a Google Play Console para su primera revisión**. Conté el trabajo activo de definición, arquitectura, lógica principal, interfaz y marca, no los periodos pasivos de espera. De ese registro nació el nombre de Studios216: una forma de recordar el origen del proyecto.

Para dimensionar el esfuerzo que puede representar un proyecto de estas características, consideremos un **escenario hipotético de desarrollo tradicional: unas 800 horas de trabajo y un presupuesto de USD 50.000**.

Las 800 horas y el presupuesto son referencias de planificación; las 216 horas, un registro de trabajo activo. Una comparación económica entre proyectos requeriría considerar también su alcance, calidad, tarifas y composición del equipo.

Hay tres magnitudes que conviene separar: **horas de trabajo registradas, capital externo recibido y coste económico total**. WattsWise se desarrolló sin capital externo durante aquella etapa; eso no convierte en gratuitos el tiempo propio, los equipos, los servicios, el mantenimiento o el aprendizaje, ni elimina el coste de oportunidad. La financiación responde de dónde salen los recursos; el coste, qué valor representan en conjunto.

El hito de las 216 horas fue, además, **el envío a revisión**, no una publicación instantánea. [Google explica que el proceso de revisión y la disponibilidad pública son estados diferentes](https://support.google.com/googleplay/android-developer/answer/9859654?hl=es).

## El resultado visible y la lección menos evidente

WattsWise convirtió aquella necesidad inicial en una aplicación de cálculo eléctrico con herramientas que comparten información, lo que permite abordar tareas relacionadas sin reconstruir todo el recorrido desde cero.

El producto continuó evolucionando después de su primer envío. Actualmente reúne herramientas para cálculos de potencia, caída de tensión, estimaciones de cortocircuito, referencias de conductores y otras utilidades de diagnóstico, que pueden explorarse en la [ficha pública de WattsWise en Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise).

El aprendizaje que dio origen a Studios216 fue más allá de una aplicación. La IA puede reducir la distancia entre una idea técnica y su primera implementación, mientras que el conocimiento del problema permite definir qué relaciones matemáticas, datos y comportamientos debe respetar el software. Lo que no desaparece al [convertir una idea en un producto funcional](/articles/es/de-una-idea-a-un-producto-funcional/) es la necesidad de decidir **qué construir, qué comprobar, qué corregir y cuándo aceptar el resultado**.

Empecé queriendo dejar de repetir cálculos en Excel. Terminé con un cambio de método: convertir conocimiento técnico repetido en un sistema reutilizable, usar la IA para acelerar la ejecución y conservar la responsabilidad de ingeniería. **Las 216 horas explican cuánto duró una etapa; las decisiones tomadas durante ese tiempo explican por qué merecía la pena contarla.**