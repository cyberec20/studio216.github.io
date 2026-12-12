# De una idea a un producto funcional: lo que he aprendido construyendo software con IA

Hace unos años, muchas ideas de software podían pasar meses entre una libreta y una hoja de cálculo. Quedaban detenidas en esa frase que muchos hemos dicho alguna vez: «algún día habría que construir esto». Hoy, si trabajas con IA, tu idea puede recorrer esa distancia mucho más rápido. Los modelos razonan sobre código, los agentes usan herramientas y los entornos conectan más etapas.

En mis propios proyectos, esa velocidad me ha enseñado algo: **que una aplicación aparezca rápido no significa que ya exista un producto**. La diferencia se aprecia cuando alguien empieza a depender de ella.

La IA puede ayudarme a explorar una arquitectura, proponer un modelo de datos, escribir una API o construir una interfaz. También puede generar pruebas, revisar errores y documentar decisiones. Sin embargo, producir más código no elimina el criterio: desplaza mi atención hacia el comportamiento correcto y la evidencia necesaria para aceptar el resultado.

## Una demo que funciona todavía puede estar lejos de estar lista

Ver una aplicación aparecer en minutos tiene algo seductor. Escribes una instrucción y el modelo genera componentes, conecta una base de datos y crea algunas rutas. De pronto, hay algo que puedes abrir en el navegador. Si además la interfaz se ve bien, la sensación de avance es enorme. Y es avance; no hay razón para restarle valor.

Un prototipo puede validar una hipótesis, hacer visible un flujo o permitir una conversación que antes solo existía en abstracto. Un producto mínimo viable (MVP) también puede ser exactamente lo necesario en una etapa temprana. El problema empieza cuando confundimos **«puedo demostrarlo»** con **«puedo ponerlo delante de usuarios reales y responder por su comportamiento»**.

Imagina una aplicación para guardar proyectos privados. En la demo, crear un proyecto y volver a abrirlo parece suficiente.

Con dos cuentas distintas surge otra pregunta: ¿puede una persona consultar el proyecto de otra? Si la conexión falla mientras se guarda un cambio, ¿queda el proyecto en un estado coherente o se pierde información?

Operar para usuarios exige otras garantías: datos consistentes, permisos que realmente limiten el acceso y estados que no se contradigan. También hacen falta un despliegue reproducible, mecanismos de recuperación y suficiente observabilidad para reconstruir qué ocurrió. Las pruebas, la seguridad y la trazabilidad permiten comprobar esas condiciones.

La diferencia no está únicamente en sumar funcionalidades. Está en pasar de **mostrar que algo puede funcionar** a **demostrar que puede funcionar bajo condiciones reales**.

Por eso un video de «construí un SaaS completo con IA en una tarde» puede ser impresionante y mostrar solo una parte del recorrido. En [la historia de WattsWise](/articles/es/de-excel-a-wattswise-en-216-horas/) registré 216 horas de trabajo activo, desde el primer boceto hasta el envío de la versión 1.0.0 a Google Play Console para su primera revisión. El registro tiene un límite claro: no mide el tiempo hasta su publicación ni toda la vida del producto.

## La IA cambia el reparto del esfuerzo, no elimina el ciclo de desarrollo

El informe [DORA 2025 sobre desarrollo de software asistido por IA](https://dora.dev/research/2025/dora-report/) describe a la IA como un **amplificador**: magnifica fortalezas y debilidades del sistema de trabajo que ya existe. La herramienta no repara por sí sola una forma de trabajar débil, pero reducirla a un autocompletado tampoco explica el cambio. DORA sugiere que el efecto depende del sistema que rodea a la IA, no que mejore cualquier proyecto.

Cuando la implementación se acelera, cambia el reparto del esfuerzo. Producir una primera versión puede costar menos; definir el comportamiento correcto, conservar contexto, revisar decisiones y verificar resultados puede volverse proporcionalmente más importante. La generación de código no hace desaparecer esas actividades: **las desplaza hacia el centro del trabajo**.

Ya no pienso el recorrido únicamente como «idea → código». Me resulta más útil una secuencia que incluya lo que ocurre antes y después de implementar:

1. Idea → problema → criterios.
2. Arquitectura → implementación.
3. Pruebas → auditoría → corrección.
4. Despliegue → observación → retroalimentación → mejora.

La IA puede intervenir en casi todas esas etapas; lo importante es que **no todas dependan de la misma clase de razonamiento ni de la misma fuente de verdad**. Para explorar una arquitectura sirve el criterio técnico; para comprobar un permiso definido, una prueba reproducible. El uso real, a su vez, puede revelar necesidades que la primera especificación no contemplaba.

## Más velocidad exige mejores mecanismos para inspeccionar y volver atrás

Cuanto más rápido puede un agente modificar un sistema, más necesito saber qué cambió, comparar estados, reproducir resultados y regresar a una versión anterior cuando algo sale mal.

Git, los entornos aislados, los contenedores, las pruebas automatizadas, la integración continua y la revisión de cambios no pierden relevancia frente a los agentes. Ocurre lo contrario: les dan una superficie más segura sobre la cual operar.

Volver a una versión de código, sin embargo, no recupera automáticamente los datos. Si un cambio los transforma, la recuperación necesita su propio procedimiento y pruebas.

La guía de [GitHub para revisar código generado por IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) propone empezar con pruebas automatizadas y análisis estático; después pide verificar que el cambio encaje con el propósito, los requisitos y la arquitectura del proyecto. Un cambio puede compilar y superar las pruebas existentes sin haber resuelto correctamente el problema que pretendíamos resolver.

De ahí sale una regla práctica que uso cada vez más: **a mayor velocidad de generación, mayor capacidad de inspección y reversión**. Cualquier herramienta capaz de producir muchos cambios con rapidez también puede escalar una mala decisión; la IA no es una excepción.

## Cuando el proyecto crece, preservar la intención se vuelve parte de la arquitectura

En un proyecto pequeño podemos conservar muchas decisiones en la cabeza: por qué elegimos cierta estructura, qué parte no debe tocarse o cuándo una regla admite una excepción. Con agentes, ese modelo deja de escalar muy pronto.

Un modelo no comparte nuestra historia de decisiones ni sabe qué conversación contiene una restricción crítica. Si el proyecto depende de ese conocimiento, hay que convertirlo en algo recuperable: especificaciones, ejemplos, contratos, documentación, pruebas, reglas, registros de decisión o memoria útil.

Esto conecta directamente con [La IA no elimina la ingeniería; la obliga a volverse más explícita](/articles/es/la-ia-no-elimina-la-ingenieria/): al delegar más ejecución, decisiones que antes podían permanecer implícitas tienen que transformarse en criterios observables.

La especificación deja de ser un documento que se escribe al principio y se olvida: funciona como una interfaz entre intención y ejecución. En la aplicación de proyectos privados, «solo el titular puede acceder a sus proyectos» sería un requisito; los resultados de una prueba con dos cuentas serían evidencia. El motivo de esa regla debería quedar disponible para quien modifique el sistema después.

La memoria también cambia de función: no necesito que el sistema recuerde «todo», sino aquello que podría modificar una decisión futura.

Demasiadas instrucciones, documentación obsoleta o memoria irrelevante pueden dificultar el trabajo tanto como la falta de contexto. El criterio útil no es cuánto puedo almacenar, sino **qué información merece seguir activa y por qué**.

## Seguridad y calidad deben entrar antes de que la aplicación «funcione»

También dejé de ver seguridad, calidad y mantenibilidad como una inspección final que aparece cuando la interfaz ya responde. [NIST, en su Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final), plantea justamente lo contrario. Las prácticas de desarrollo seguro deben integrarse a lo largo del ciclo, no añadirse al final como un parche.

Si una funcionalidad puede aparecer en minutos, descubrir tarde un modelo de permisos incorrecto, una ruta que expone información sensible o una decisión arquitectónica casi imposible de probar puede resultar más costoso.

En el ejemplo anterior, no bastaría comprobar que el titular puede abrir su proyecto: también habría que demostrar que otra cuenta no puede acceder, ni siquiera mediante una solicitud directa a la API. Ocultar un botón no equivale a impedir el acceso.

Prefiero incorporar controles durante la construcción: pruebas donde exista comportamiento verificable, validaciones automáticas para reglas claras, revisiones específicas en cambios de alto riesgo y aprobación humana cuando el impacto o la incertidumbre lo justifiquen.

La IA puede ayudar a crear y ejecutar muchos de esos controles; **no debería ser la única autoridad que determine si su propio resultado es aceptable**.

## Orquestar es coordinar decisiones, no acumular agentes

La palabra «orquestación» suele asociarse con varios agentes trabajando en paralelo. Para mí, orquestar significa decidir **qué trabajo debe ocurrir, en qué orden, con qué contexto, mediante qué herramienta, bajo qué restricciones y con qué evidencia de salida**.

A veces harán falta varios agentes; otras veces bastarán uno solo, buenas herramientas y bastante software determinístico. En [¿Realmente necesitamos otro agente de IA… o el sistema ya debería saberlo?](/articles/es/realmente-necesitamos-otro-agente/) desarrollé precisamente esa frontera: si una decisión ya es estable, repetible y objetivamente verificable, quizá convenga convertirla en una capacidad del sistema en lugar de razonarla de nuevo en cada ejecución.

La [guía de OpenAI para construir agentes](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) apunta en una dirección compatible: empezar con fundamentos simples, ofrecer herramientas e instrucciones claras y establecer límites de actuación (guardrails). También recomienda conservar mecanismos de intervención humana, especialmente ante fallas repetidas o acciones de alto riesgo.

**Orquestar no significa maximizar autonomía; significa asignarla donde aporta valor y poner límites donde reducen riesgo**.

## La IA también puede auditar; la aceptación necesita una referencia externa

La misma IA que implementa puede colaborar en la revisión: proponer pruebas, buscar inconsistencias, comparar archivos, analizar registros o sugerir escenarios que no habíamos considerado. Un segundo modelo o un agente separado también puede aportar otra perspectiva y reducir la dependencia de un único contexto.

Si el criterio de aceptación es «el agente dice que terminó», ni siquiera otro agente resuelve el problema: la definición sigue siendo circular. Necesitamos una referencia externa contra la cual contrastar el resultado: una prueba, un contrato, un requisito, una simulación, datos conocidos, revisión humana o una combinación de esas evidencias.

En ingeniería, no bastaba preguntar al contratista si había terminado. Existían planos, especificaciones, pruebas, listas de pendientes (punch lists) y criterios de cierre. El desarrollo asistido por IA merece la misma disciplina, aunque hoy muchas de esas actividades puedan ejecutarse con mayor velocidad.

Me resulta útil separar dos verbos: **generar** y **aceptar**. La IA puede generar muchísimo; aceptar sigue significando demostrar que el resultado satisface lo que importa.

## La habilidad que gana peso es dirigir el sistema de trabajo

El cambio más interesante no es poder pedir código sin escribir cada línea. Es que una parte creciente del trabajo se desplaza hacia decisiones de mayor nivel.

Hay que saber cuándo explorar y cuándo consolidar. Si una implementación no satisface lo esperado, ¿necesita otra iteración o está mal definido el problema? Puede convenir cambiar de modelo, de herramienta o corregir algo más básico: la especificación.

Y, sobre todo, hay que decidir qué evidencia es suficiente para avanzar.

El criterio técnico gana otra dimensión: combina arquitectura, requisitos, conocimiento del dominio, uso de herramientas, evaluación, aseguramiento de la calidad (QA) y seguridad. Incluye la capacidad de detener el proceso cuando algo «funciona» pero todavía no está bien.

No es simplemente prompting; **es dirección técnica asistida por IA**.

## Antes de llamar «producto» a lo que construimos, usaría siete preguntas

No existe una lista universal capaz de declarar que cualquier software está listo. Aun así, estas siete preguntas me ayudan a distinguir una demostración prometedora de algo que empieza a comportarse como producto:

1. **¿Resuelve el problema correcto?** Que una función opere no significa que responda a la necesidad real.

2. **¿El comportamiento importante está especificado?** Especialmente permisos, estados, errores, límites y excepciones.

3. **¿Puedo demostrar que lo crítico funciona?** No solo mediante una conversación, sino con pruebas, datos, contratos o evidencia observable.

4. **¿Sé qué cambió y puedo volver atrás?** Versionado, trazabilidad y reversión se vuelven esenciales cuando la velocidad aumenta.

5. **¿Qué ocurre cuando algo falla?** Un sistema también se define por cómo mantiene un servicio limitado, se recupera y comunica los errores. Si se interrumpe la conexión, por ejemplo, no debería confirmar un guardado que el servidor no ha confirmado.

6. **¿Qué necesita revisión humana?** Algunas decisiones pueden automatizarse; otras requieren una aprobación explícita por su impacto o incertidumbre.

7. **¿Qué sabremos después del despliegue?** Registros, métricas, comentarios de los usuarios y observabilidad convierten el uso real en información para la siguiente iteración. En el ejemplo de los proyectos privados, los intentos de acceso rechazados y los errores al guardar pueden orientar esa revisión, sin registrar los datos privados de los usuarios.

Si no puedo responder varias de estas preguntas, quizá tenga algo valioso. Simplemente todavía no lo consideraría listo para asumir las responsabilidades de un producto.

## La distancia desde la idea es menor; la dirección importa más

La IA ha reducido el costo de traducir una intención en una implementación inicial. Eso abre posibilidades para personas que conocen profundamente un problema, aunque no hayan pasado su carrera escribiendo código. Reducir esa barrera no elimina las demás; cambia su importancia relativa.

Ya no me impresiona únicamente que una IA pueda construir algo rápido. Me interesa una pregunta más exigente: **¿podrá ese sistema seguir siendo comprensible, verificable y mantenible cuando deje de ser una demo y empiece a tener consecuencias reales?**

Ahí está el salto importante. La IA acorta el trayecto desde la idea hasta una primera versión. **La ingeniería, la orquestación y la validación deciden si esa velocidad puede convertirse en algo que otros usen con confianza y que nosotros podamos sostener**.

---

## Referencias

- [DORA — *State of AI-assisted Software Development 2025*](https://dora.dev/research/2025/dora-report/): IA como amplificador de las fortalezas y debilidades del sistema de trabajo.
- [GitHub Docs — *Review AI-generated code*](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code): pruebas, análisis automático, revisión de contexto, requisitos y arquitectura.
- [NIST — *Secure Software Development Framework (SSDF) Version 1.1*](https://csrc.nist.gov/pubs/sp/800/218/final): prácticas de desarrollo seguro integradas en el ciclo de vida del software.
- [OpenAI — *A practical guide to building agents*](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/): herramientas, guardrails, simplicidad arquitectónica e intervención humana.
