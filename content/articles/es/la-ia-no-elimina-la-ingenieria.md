# La IA no elimina la ingeniería; la obliga a volverse más explícita

Si ya trabajas con IA para construir software, probablemente reconoces una de sus promesas más atractivas: **«dile lo que quieres y te lo construye»**.

En parte, es verdad. Un agente puede leer tu repositorio, proponer una arquitectura, escribir código y ejecutar pruebas en poco tiempo.

El problema aparece después: **producir un resultado no es lo mismo que demostrar que ese resultado cumple**.

Quienes venimos de ingeniería conocemos bien esa distancia. Una instalación eléctrica no se acepta porque el contratista diga «terminé»; una obra no se libera porque visualmente parezca lista; un equipo no entra en servicio porque alguien asegure que funciona. Hay planos, especificaciones, criterios de aceptación, inspecciones, pruebas, observaciones y cierre de hallazgos.

La IA no elimina esa lógica; la vuelve todavía más necesaria. Si podemos obtener una primera versión más rápido, conviene saber de antemano **qué significa que esa versión sea correcta**.

## La primera entrega no es la aceptación

Esta fue una de las primeras ideas que trasladé de la ingeniería tradicional al trabajo con IA.

En un proyecto industrial, un proveedor puede entregar un tablero, una memoria de cálculo o un plano; ese entregable puede verse bien y, aun así, contener una desviación. Por eso existe la revisión técnica: se contrasta lo entregado con aquello que debía cumplirse.

Con software generado por IA ocurre algo parecido: el código puede compilar, las pruebas existentes pueden pasar y la interfaz puede verse correcta. Incluso si el agente informa que terminó su plan, podemos tener el problema equivocado resuelto de manera impecable.

Imagina que le pides un filtro por fecha para un informe. Si las pruebas solo comprueban que devuelve una lista, podrían pasar aunque esta incluya registros fuera del intervalo. El código funciona en el sentido más básico, pero no cumple la intención del filtro.

[GitHub](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) lo plantea de forma muy concreta en su propia guía para revisar código generado por IA: primero recomienda ejecutar pruebas y análisis automáticos; después, comprobar que el cambio **encaje con el propósito y la arquitectura del proyecto**. La pregunta no es solo si el código funciona, sino si resuelve el problema correcto y respeta las restricciones que importan. En el ejemplo del informe, eso implica comprobar qué registros devuelve, no únicamente que devuelva algo.

Ahí aparece una distinción que me resulta útil: **generar es producir una propuesta; aceptar es demostrar que la propuesta satisface un criterio**. La segunda parte sigue siendo ingeniería.

## La IA desplaza el cuello de botella hacia la definición

Cuando escribir código absorbía gran parte del esfuerzo, era natural concentrarse en la implementación. Con los agentes, esa relación está cambiando.

Si un agente puede producir en minutos algo que antes requería horas, «¿cómo implemento esto?» deja de ser la única pregunta importante. ¿Qué problema resolvemos y qué comportamiento debe conservarse? Necesitamos delimitar los riesgos, las restricciones, las desviaciones admisibles y la evidencia que nos permitirá aceptar el cambio.

En otras palabras: **la IA abarata parte de la ejecución, pero encarece la ambigüedad**.

Una instrucción vaga puede convertirse rápidamente en mucho código, muchos cambios y mucho trabajo que revisar. Si el objetivo está claro, esa misma velocidad ayuda a avanzar; si no, acelera también el retrabajo.

El informe [DORA 2025](https://dora.dev/research/2025/dora-report/) sobre desarrollo de software asistido por IA llega a una idea parecida desde otro ángulo. Describe la IA como un **amplificador** de las fortalezas y debilidades que ya existen en un equipo y en su sistema de trabajo.

En [el resumen publicado por Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report), el 90 % de los profesionales tecnológicos encuestados reporta usar IA en el trabajo; más del 80 % dice percibir ganancias de productividad. Al mismo tiempo, el 30 % declara poca o ninguna confianza en el código generado por IA.

Son resultados de una encuesta, no una medición universal de productividad. La combinación es reveladora: **usar más IA y confiar ciegamente en ella no son la misma cosa**.

## Cuando la especificación se vuelve parte del sistema

En ingeniería, una buena especificación no existe para llenar páginas, sino para reducir interpretaciones incompatibles.

[NASA](https://www.nasa.gov/reference/system-engineering-handbook-appendix/), por ejemplo, dedica parte de su *Systems Engineering Handbook* a cómo escribir requisitos y a cómo definir, desde el desarrollo de esos requisitos, el método con el que después serán verificados. Su matriz de verificación conecta cada requisito con la forma de demostrar que se cumplió.

Esa idea se vuelve especialmente poderosa cuando trabajamos con agentes. No basta con decir:

> Implementa esta funcionalidad.

Es mucho más útil que el sistema conozca también:

- El objetivo y el alcance: qué debe cambiar y qué queda fuera.
- Las restricciones y las interfaces que no deben romperse.
- Los criterios de aceptación y las pruebas esperadas.
- Los riesgos que requieren revisión.

No hace falta un documento de cincuenta páginas para cada tarea.

Volvamos al filtro del informe: el requisito podría establecer que las fechas inicial y final son inclusivas. Para comprobar esos límites, podríamos preparar registros en ambas fechas, justo antes y justo después, y comparar los resultados con lo esperado. También habría que verificar que el informe sin filtro conserve su comportamiento.

El nivel de detalle depende de lo que esté en juego: no exige el mismo control cambiar un rótulo que alterar un cálculo. Cuanto más autónomo sea el agente, menos quiero que las decisiones importantes dependan de adivinanzas.

Por eso veo la especificación como algo más que una instrucción inicial: una **interfaz entre intención y ejecución**. Guía la implementación, alimenta las pruebas y sirve de referencia para auditar el resultado.

## Mi flujo se parece más a una punch list que a un prompt

La analogía que más me ha servido viene de la fiscalización y el control de calidad.

Cuando una obra está cerca de terminar, la revisión no consiste en preguntar al contratista si cree que todo está bien: se inspecciona el entregable y los incumplimientos se convierten en hallazgos concretos. Esos hallazgos entran en una lista de pendientes (*punch list*). Cada uno se corrige, se verifica de nuevo y, si la evidencia lo permite, se cierra.

Mi forma de trabajar con IA terminó pareciéndose mucho a eso:

1. planificar
2. implementar con IA
3. auditar
4. convertir desviaciones en hallazgos
5. corregir
6. verificar de nuevo
7. aceptar

La utilidad del flujo está en que cada etapa deja evidencia. La planificación hace explícito lo esperado; después, la implementación produce el cambio que la auditoría compara con la intención. Los hallazgos convierten un «algo no me convence» en problemas verificables.

Si aparece un registro fuera del intervalo, el hallazgo debe identificar el dato, el filtro aplicado y la diferencia entre lo esperado y lo observado. En lugar de pedir «arregla el filtro», tenemos una observación que podemos reproducir. Después de corregirla, repetimos esa prueba y las pertinentes de no regresión.

Una segunda IA puede ayudar a revisar, pero no resuelve por sí sola el problema de gobernanza: un modelo puede implementar y otro auditar. Podemos usar ciclos de evaluación y mejora, como el patrón *evaluator-optimizer* que describe [Anthropic](https://www.anthropic.com/engineering/building-effective-agents), donde una salida se evalúa contra criterios claros y vuelve a iterarse. La revisión aporta otra perspectiva; aceptar el resultado exige decidir cuáles son esos criterios y cuándo la evidencia es suficiente.

Esta diferencia entre cerrar una tarea y aceptar un producto también es el centro de [La IA dijo «terminado». El producto tenía otra opinión](/articles/es/la-ia-dijo-terminado/).

## La autoridad técnica no desaparece; cambia de lugar

Este es el cambio que considero más importante: si la IA escribe una parte creciente del código, el valor humano no desaparece; se desplaza.

Antes dedicábamos buena parte del trabajo a producir cada línea, cálculo, documento o procedimiento. Ahora podemos delegar más ejecución y dedicar atención a otra responsabilidad: **definir, limitar, verificar y aceptar**.

El profesional sigue teniendo que decidir qué se quiere construir, qué riesgo es razonable, qué arquitectura debe preservarse, qué información es confiable, qué excepción necesita juicio y qué resultado puede pasar a producción.

[NIST](https://airc.nist.gov/) utiliza el término **TEVV —testing, evaluation, verification and validation—** como parte central de su enfoque para gestionar riesgos de sistemas de IA. La idea no es desconfiar de toda salida generativa. Cuando una afirmación o un comportamiento pueden comprobarse, conviene diseñar la comprobación en lugar de confiar solo en la respuesta.

Esto también conecta con una pregunta que desarrollé después en [¿Realmente necesitamos otro agente de IA… o el sistema ya debería saberlo?](/articles/es/realmente-necesitamos-otro-agente/). Cuando una decisión ya es estable, repetible y verificable, parte de ese conocimiento puede dejar de vivir en conversaciones y convertirse en reglas, pruebas y software determinístico.

La IA puede ayudarnos a llegar ahí. Mientras sus condiciones sigan siendo válidas, una regla verificable no necesita discutirse en cada ejecución. La aceptación técnica necesita un punto de referencia que exista fuera de la propia respuesta del modelo.

## La ingeniería se vuelve más explícita porque lo implícito escala mal

Cuando trabajas solo, muchas decisiones pueden vivir en tu cabeza: sabes qué parte del sistema no quieres tocar, por qué existe una regla y cuándo admite una excepción. Puedes reconocer una solución que «funciona», pero viola la arquitectura.

Un agente no comparte automáticamente esa historia. Si la decisión importa, hay que sacarla de la cabeza y convertirla en contexto, regla, prueba, contrato, ejemplo o criterio de aceptación. Un requisito explica qué debe ocurrir; un registro de decisión de arquitectura puede explicar por qué se eligió una solución y no otra.

Eso puede parecer más trabajo al principio, pero también produce algo valioso: **el conocimiento deja de depender exclusivamente de la memoria de una persona o de una conversación concreta**.

Esa es una de las razones por las que mi manera de [trabajar mejor con la IA](/articles/es/interactuando-con-la-ia/) ha ido alejándose de la búsqueda del «prompt perfecto». A medida que la tarea crece, deja de importar tanto encontrar una frase brillante. Importa construir suficiente contexto y controles para avanzar sin perder la intención.

La especificación no elimina el juicio, sino que lo hace visible; la prueba no elimina la creatividad, sino que define qué no queremos romper. La auditoría no ralentiza necesariamente a la IA; evita que confundamos velocidad con cierre.

## Entonces, ¿qué debería quedar explícito?

No existe una plantilla universal. Antes de delegar una tarea importante a un agente, intento responder estas cinco preguntas:

- **¿Qué resultado queremos?** No solo qué archivo debe cambiar, sino qué comportamiento debería existir al final.
- **¿Qué restricciones importan?** Arquitectura, seguridad, datos, compatibilidad, alcance, costos o cualquier límite real.
- **¿Cómo sabremos que cumple?** Pruebas, criterios observables, comparaciones, validadores o revisión humana.
- **¿Qué evidencia debe quedar?** Logs, tests, diffs, reportes, artefactos o cualquier rastro que permita auditar lo hecho.
- **¿Quién acepta el resultado?** Un agente puede declarar terminado su trabajo; eso no significa que el sistema deba declararlo aceptado.

La diferencia parece pequeña, pero cambia nuestra conversación con la IA. Ya no preguntamos únicamente **«¿puedes hacerlo?»**; definimos **«esto es lo que significa hacerlo bien»**.

## La velocidad no elimina la responsabilidad

La IA puede acortar mucho el tiempo entre una idea y una primera implementación. No veo ninguna razón para renunciar a esa ventaja.

Pero cuanto más rápida es la ejecución, más costoso puede resultar dejar ambiguo el objetivo. Por eso no veo la ingeniería y la IA como fuerzas que compiten, sino como una redistribución del trabajo. La máquina puede asumir más producción, exploración y repetición; el humano puede dedicar más atención a intención, arquitectura, riesgo, evidencia y aceptación.

**La IA no elimina la ingeniería; hace que las decisiones de ingeniería que antes podían permanecer implícitas tengan que volverse visibles: más explícitas, más trazables, más verificables.**

Esa es, para mí, una de las transformaciones más interesantes del trabajo con IA: no dejamos de pensar como ingenieros; necesitamos expresar mucho mejor qué significa que algo esté realmente bien hecho.

---

## Referencias

- DORA, **State of AI-assisted Software Development 2025**: https://dora.dev/research/2025/dora-report/
- Google Cloud, **Announcing the 2025 DORA Report: State of AI-Assisted Software Development**: https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- GitHub Docs, **Review AI-generated code**: https://docs.github.com/en/copilot/tutorials/review-ai-generated-code
- NASA, **Systems Engineering Handbook — Requirements Verification Matrix and Validation Plan**: https://www.nasa.gov/reference/system-engineering-handbook-appendix/
- NIST, **AI Risk Management Framework / AI Resource Center**: https://airc.nist.gov/
- Anthropic, **Building Effective AI Agents — evaluator-optimizer workflow**: https://www.anthropic.com/engineering/building-effective-agents