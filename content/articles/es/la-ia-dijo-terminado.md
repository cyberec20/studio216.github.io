# La IA dijo «terminado». El producto tenía otra opinión

Al trabajar con agentes de código, la escena se vuelve familiar: la terminal avanza sola mientras el agente abre archivos, analiza el proyecto, escribe código y ejecuta pruebas. Cuando encuentra errores, los corrige y continúa con la siguiente tarea.

En algunas sesiones, el agente trabajaba diez minutos; en otras, media hora o más. Podía apartarme un rato y, al volver, encontraba varios archivos modificados, componentes nuevos y otra fase marcada como completada.

Era difícil no sentir que estaba viendo el futuro. El producto parecía avanzar sin necesidad de mi intervención constante. Y, técnicamente, avanzaba.

El problema aparecía al abrir la aplicación.

No encontraba un desastre; de hecho, eso habría sido más fácil de detectar. Había pantallas, flujos funcionales, componentes razonables y pruebas verdes. El agente había construido una interpretación plausible de lo pedido.

Y, aun así, existía una distancia entre **«la tarea está terminada»** y **«la funcionalidad está realmente cerrada dentro del producto»**.

La diferencia entre esas dos afirmaciones cambió mi forma de trabajar con agentes.

## «Terminado» no es un estado técnico suficiente

Un agente puede completar su plan, ejecutar cada paso previsto e incluso escribir pruebas que pasan. Son señales de progreso, no necesariamente de aceptación.

En ingeniería, [NASA separa verificación y validación](https://www.nasa.gov/reference/5-4-product-validation/). La verificación aporta evidencia de que **el producto fue construido correctamente** respecto de requisitos definidos; la validación comprueba si **se construyó el producto correcto** para las expectativas del usuario y el entorno en el que debe funcionar.

Con software generado por agentes ocurre algo parecido. Una prueba puede demostrar que cierta función devuelve el valor esperado; otra puede comprobar que un endpoint (punto de acceso de la API) responde correctamente. Eso es importante, pero queda otra pregunta: **¿puede el usuario completar la tarea de la manera en que el producto debía permitirlo?**

Esa pregunta rara vez cabe completa en una línea verde de integración continua (CI).

Ya había observado algo parecido al pasar [de una idea a un producto funcional](/articles/es/de-una-idea-a-un-producto-funcional/): una primera implementación puede ser valiosa sin ser todavía un producto aceptado.

## El agente puede cerrar su interpretación, no necesariamente la intención original

El agente no trabajaba desde cero. Tenía un documento de requisitos del producto (PRD), documentación, reglas y archivos del proyecto. Además, el trabajo estaba dividido por fases: leer la especificación, planificar, implementar, ejecutar pruebas y marcar tareas como completadas.

Durante un tiempo confié en que contexto, planificación y pruebas serían suficientes para mantener el producto alineado.

Ayudaban mucho, pero no cubrían todo.

Hay una parte de la intención que solo se vuelve evidente cuando usamos el producto. Un documento puede definir usuarios, permisos, pantallas, acciones y reglas. Al recorrer el flujo aparecen preguntas nuevas: ¿esta acción ocurre aquí o debería suceder un paso antes? ¿El usuario entiende qué hacer después? ¿La información es suficiente para decidir?

También hay que mirar más allá del caso ideal: ¿qué ocurre si algo falla? ¿La funcionalidad está integrada con lo anterior o simplemente existe al lado? ¿Resuelve el problema completo o solo su parte más obvia?

La especificación reduce ambigüedad; el uso revela la que permanece.

Ahí entendí algo importante: **un agente puede cerrar correctamente su interpretación del contexto y, aun así, no haber alcanzado la intención completa del producto**.

## Los tests verdes pueden ser correctos y todavía insuficientes

Una prueba solo puede comprobar aquello que fue expresado como condición verificable. El resultado puede ser correcto; lo que falta quizá sea la condición que nadie incluyó.

[GitHub recomienda, al revisar código generado por IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code), comenzar con pruebas y análisis estático; después, verificar que el cambio encaje con el propósito, los requisitos y la arquitectura del proyecto.

El riesgo aparece cuando el mismo ciclo produce interpretación, implementación y prueba. El modelo puede leer un requisito, interpretarlo parcialmente, construir según esa lectura y generar pruebas que demuestran que **su propia interpretación** funciona.

El círculo puede cerrarse perfectamente y seguir estando incompleto.

Por eso trato un resultado verde como una pieza de evidencia dentro de una decisión mayor. Para aceptar la funcionalidad, necesito contrastarlo con el requisito y con el resultado que el usuario debe poder alcanzar.

## La distancia entre «funciona» y «funciona como debe»

Cuando revisaba el producto, las desviaciones rara vez eran dramáticas. Algunas funcionalidades llegaban hasta cierto punto y se detenían; otras resolvían el caso básico, pero no todo lo que el flujo real necesitaba. Había acciones que existían técnicamente y aún no encajaban en la experiencia completa.

Esa clase de problema es más difícil de detectar precisamente porque **casi todo parece correcto**.

Una pantalla rota exige atención. Un flujo que casi funciona puede sobrevivir varios ciclos antes de que alguien note lo que falta.

Imagina una función para exportar un documento revisado: la prueba confirma que se genera un archivo. Sin embargo, si el resultado omite una anotación que el usuario necesita para localizar un cambio, ¿basta con que la descarga funcione? El archivo existe; la tarea del usuario sigue incompleta.

Ahí es donde la revisión funcional se distingue de la revisión de código. No necesito inspeccionar cada variable para descubrir que el usuario no puede terminar una tarea. Necesito abrir la funcionalidad, recorrerla como usuario, probar casos menos cómodos y comparar lo que ocurre con la intención original.

En otro artículo expliqué por qué [la IA no elimina la ingeniería; la obliga a volverse más explícita](/articles/es/la-ia-no-elimina-la-ingenieria/). Aquí esa idea plantea una pregunta concreta: **¿qué evidencia permite aceptar lo implementado?**

## Cuando la revisión llega demasiado tarde, aparece deuda de alineación

El problema crece cuando acumulamos varias fases antes de revisar funcionalmente.

Una funcionalidad incompleta puede dejar puntos abiertos que, aislados, parecen pequeños. La siguiente empieza a construirse sobre decisiones que todavía no habíamos validado por completo. Una pantalla depende de un flujo parcial; un nuevo módulo da por cerrada una regla anterior; una integración consolida una interpretación que aún no habíamos aceptado.

El sistema sigue creciendo y, al mismo tiempo, aumenta la distancia entre lo que existe y lo que queríamos construir.

A esa distancia la llamo **deuda de alineación**: trabajo nuevo construido sobre una comprensión que todavía no habíamos validado suficientemente.

La deuda técnica suele referirse a decisiones de implementación que encarecen cambios futuros. La deuda de alineación puede existir incluso con código limpio, buenas pruebas y una arquitectura razonable. Su origen está en otro lugar: **seguimos avanzando antes de confirmar que la dirección era correcta**.

La velocidad de los agentes puede amplificarla. Cuantas más capas se construyan sobre una decisión sin validar, más trabajo podría verse afectado al corregirla.

## El checkpoint cambia dónde ponemos la autonomía

La respuesta no fue quitar autonomía al agente; eso habría desperdiciado una de sus mayores ventajas.

Fue separar mejor dos cosas: **autonomía para implementar** y **autoridad para aceptar**.

Dentro de una funcionalidad, el agente puede investigar, planificar, escribir código, ejecutar pruebas, corregir errores y volver a intentar. Para aceptarla, en cambio, necesito evidencia suficiente de que cumple su propósito dentro del producto.

En la práctica, el ciclo se parece más a esto:

1. Intención → criterios de aceptación.
2. Implementación con agente → pruebas y validadores.
3. Revisión funcional → hallazgos (lista de pendientes o *punch list*).
4. Corrección → revalidación → aceptación.

La palabra importante no es «humano» frente a «IA»; es **checkpoint**, un punto de control que impide avanzar sin la evidencia necesaria.

Algunos controles pueden ser determinísticos: pruebas, esquemas, contratos, comprobación de tipos, análisis de código (linting), validaciones de seguridad y pruebas de no regresión. Otros siguen necesitando juicio: arquitectura, experiencia de usuario, coherencia de producto, situaciones ambiguas o efectos secundarios difíciles de formalizar.

La [guía de OpenAI para construir agentes](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) recomienda combinar autonomía con límites de actuación (guardrails) e intervención humana, especialmente cuando se superan umbrales de fallo o existen acciones sensibles. Para flujos más maduros, sus herramientas de evaluación plantean revisar trazas, llamadas a herramientas, transferencias entre agentes y comportamiento de principio a fin, no solo la salida final. ([OpenAI — Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals))

Lo observado en la práctica coincide con ese principio: **la autonomía funciona mejor cuando el sistema sabe dónde detenerse a pedir evidencia**.

## El «último kilómetro humano» no significa programar a mano

Durante mucho tiempo pensé que supervisar a un agente significaba revisar el código que escribía. Hoy lo veo de otra manera.

Mi intervención principal ocurre en el nivel de producto: abrirlo, usarlo, comparar resultados y detectar qué falta. Cuando encuentro una desviación, no necesito decir «programaste mal esta función». Puedo describir lo observado y el comportamiento esperado.

En el ejemplo de la descarga, el primer hallazgo se expresaría así; otros hallazgos podrían adoptar formas similares:

- La descarga se completa, pero el documento no conserva la anotación necesaria para localizar el cambio. El resultado esperado es que esa información siga disponible.

- Cuando ocurre esta condición, el flujo debería continuar de esta manera.

- Falta esta información para tomar la decisión.

- Esta acción existe, pero aún no está integrada con el resto del proceso.

- Estos puntos deben cerrarse antes de avanzar.

A partir de esos hallazgos, el agente puede convertir las desviaciones en tareas, implementar las correcciones y generar nuevas pruebas. Después, volvemos al punto de control: la prueba debe comprobar también aquello que faltaba y el recorrido funcional debe confirmar que el usuario ya puede completar la tarea, sin perder lo que funcionaba.

El trabajo humano no consiste necesariamente en escribir el código que falta, sino en **reconocer que todavía falta algo**.

Eso es especialmente relevante para expertos de dominio. Una persona puede no conocer cada detalle de una biblioteca de código, pero sí reconocer una regla de negocio incompleta o un flujo que viola la operación real. También puede detectar cuándo el producto «funciona» de una forma que nadie usaría en la práctica.

## La aceptación necesita evidencia, no una frase final

Cambiar el significado operativo de «terminado» empieza por definir qué evidencia hace falta para aceptar cada tipo de trabajo.

Cuanto mayor sea el impacto, más sólida debe ser la evidencia. Por ejemplo:

- **Cambio local:** diferencias claras entre versiones, una prueba específica y ausencia de regresiones relevantes.

- **Funcionalidad:** criterios de aceptación, pruebas y recorrido funcional.

- **Integración:** validación de interfaces, estados y fallos entre componentes.

- **Cambio sensible:** controles determinísticos, revisión humana y un procedimiento de reversión.

- **Funcionalidad de producto:** comportamiento correcto dentro del flujo completo, no solo existencia técnica.

[NASA describe la validación](https://www.nasa.gov/reference/system-engineering-handbook-appendix/) como una actividad planificada para demostrar que el sistema satisface las expectativas de usuarios y otras partes interesadas. Esa lógica me resulta más útil que tratar «terminado» como una etiqueta interna del agente.

El agente puede declarar que terminó su trabajo; **el sistema de ingeniería decide si el resultado está aceptado**.

## Un filtro práctico antes de avanzar a la siguiente fase

Hoy, antes de dejar que una funcionalidad se convierta en base de la siguiente, intento responder siete preguntas:

1. **¿Qué se suponía que debía poder hacer el usuario al final?** No qué archivos debían cambiar, sino qué capacidad debía existir.

2. **¿Qué evidencia demuestra que el caso principal funciona?** Pruebas, validadores, una demostración o una combinación de ellos.

3. **¿Qué ocurre fuera del caso ideal?** Errores, estados incompletos, permisos, reintentos y datos inesperados.

4. **¿La funcionalidad está integrada o simplemente existe?** Puede haber código correcto que todavía no forme parte del flujo real.

5. **¿Qué supuestos hizo el agente que todavía no hemos validado?** Especialmente sobre negocio, experiencia de usuario o arquitectura.

6. **¿Qué hallazgos quedan abiertos?** Si la lista de pendientes contiene un hallazgo que impide cumplir el propósito, la tarea no está aceptada aunque el plan original esté verde.

7. **¿Construiría tranquilamente la siguiente capa encima de esto?** Si la respuesta es no, todavía no hemos terminado.

No todas las tareas necesitan el mismo nivel de control. Un cambio pequeño no merece el mismo proceso que pagos, permisos o datos clínicos. Pero la pregunta de fondo permanece: **¿qué evidencia justifica seguir construyendo encima?**

## La velocidad necesita puntos de control

Sigo encontrando impresionante lo que un agente puede hacer sin intervención constante. Puede navegar un repositorio, entender relaciones entre archivos, escribir componentes, ejecutar herramientas y corregirse durante periodos cada vez más largos.

No quiero perder esa capacidad; quiero aprovecharla sin confundir movimiento con dirección.

Por eso intento dar autonomía dentro de límites claros y reservar la aceptación para los puntos donde importa comprobar el producto. Ese equilibrio conecta con otra pregunta: [¿realmente necesitamos otro agente… o el sistema ya debería saberlo?](/articles/es/realmente-necesitamos-otro-agente/) Cuantas más decisiones podemos convertir en reglas, pruebas y validadores, menos depende la calidad de que alguien —humano o agente— recuerde comprobarlas manualmente.

La IA puede recorrer gran parte del camino y hacerlo muy rápido; precisamente por eso conviene detenerse en los lugares correctos.

En resumen, «terminado» es una declaración; **aceptado es una conclusión respaldada por evidencia**.

---

## Referencias

- NASA, **Product Validation**: distinción entre verificación y validación; cumplimiento de requisitos frente a expectativas del usuario y entorno previsto. https://www.nasa.gov/reference/5-4-product-validation/

- NASA Systems Engineering Handbook, **Verification and Validation Plan / Requirements Verification and Validation Matrices**. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

- GitHub Docs, **Review AI-generated code**: pruebas, análisis estático, contexto, intención y arquitectura. https://docs.github.com/en/copilot/tutorials/review-ai-generated-code

- OpenAI, **A practical guide to building agents**: guardrails, intervención humana y criterios de escalamiento. https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/

- OpenAI API, **Evaluate agent workflows**: trazas, graders y evaluación end-to-end de workflows agentic. https://developers.openai.com/api/docs/guides/agent-evals
