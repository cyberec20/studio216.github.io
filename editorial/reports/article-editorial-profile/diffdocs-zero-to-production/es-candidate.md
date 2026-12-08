# DiffDocs en 3,5 meses: qué aceleró la IA y qué siguió exigiendo ingeniería

No empecé con la intención de crear una empresa de software. Quería resolver un problema que conocía de cerca: comparar documentos manualmente. Dos archivos de Word abiertos uno al lado del otro, páginas que recorrer y, en Excel, filas que revisar una a una. Una fecha distinta en un contrato, una cifra modificada en una especificación o una fila movida pueden cambiar la interpretación de un documento. Encontrar la diferencia es solo la mitad del trabajo; entender qué significa es la otra. De ahí nació DiffDocs.

De aquella necesidad a un SaaS funcional transcurrieron **3,5 meses**. El registro del proyecto sitúa el desembolso externo incremental en unos **USD 140** durante ese periodo. Una cifra mide tiempo de ejecución; la otra, dinero externo desembolsado. Ese desembolso no incluye el valor de mi trabajo profesional, el hardware disponible, la electricidad, la conectividad ni la experiencia acumulada. El coste económico total es otra cuestión, a la que volveré más adelante.

Antes de atribuir ese calendario a la IA, vale la pena mirar dos resultados que parecen contradictorios. En un experimento controlado de [Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/), una tarea concreta de programación terminó un 55,8 % más rápido con GitHub Copilot. En un ensayo de [METR con desarrolladores experimentados](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf), el tiempo aumentó un 19 % cuando se permitieron herramientas de IA en repositorios maduros. En 2026, METR explicó que su nueva muestra tampoco permitía estimar limpiamente el efecto actual: muchos desarrolladores evitaban participar si tenían que trabajar sin IA.

Una tarea delimitada y un repositorio maduro plantean problemas diferentes. El caso de DiffDocs tampoco demuestra que cualquiera pueda multiplicar por diez su productividad. Lo interesante es descubrir qué trabajo pudo comprimirse cuando el conocimiento del dominio, la arquitectura, las pruebas y las decisiones permanecieron bajo una responsabilidad clara.

## De comparar archivos a construir un SaaS

La comparación manual exige responder dos preguntas simultáneas: **¿qué cambió y qué significa ese cambio?** Una lista de diferencias puede responder la primera y dejar intacta la segunda. Mi propósito era reducir ese ruido y devolver diferencias que pudieran revisarse con contexto. En la versión pública descrita en este caso, [DOCX, PDF, XLSX y CSV](https://diffdocs.studios216.com/?lang=es) comparten una misma forma visual de distinguir contenido añadido, modificado, eliminado y movido.

El motor de comparación era necesario, pero no suficiente. Un usuario debía poder autenticarse, enviar sus archivos, recibir el resultado y gestionar sus créditos; la aplicación debía aislar usuarios y organizaciones, procesar trabajos en segundo plano, almacenar archivos temporalmente y atender facturación, webhooks y correos transaccionales. A ello se sumaban seguridad, observabilidad, pruebas y despliegue. La comparación era el centro del producto; la operación del SaaS, el sistema que debía sostenerla.

## Las piezas que hicieron posible el producto

El alcance se fue definiendo en siete áreas relacionadas:

- **ingesta y comparación documental:** DOCX, PDF, XLSX y CSV; extracción, normalización y detección de cambios.
- **procesamiento asíncrono:** tareas en segundo plano, con colas diferenciadas para cargas normales y pesadas.
- **frontend reactivo:** carga de archivos, seguimiento de trabajos y resultados renderizados.
- **multi-tenancy y acceso:** usuarios, organizaciones, permisos y aislamiento de datos.
- **billing:** créditos, checkout, webhooks y reconciliación.
- **seguridad y QA:** análisis estático y dinámico, escaneo de secretos, antimalware en uploads, endurecimiento de contenedores, smoke tests y gates de release.
- **operación:** analítica, SEO, observabilidad y despliegue reproducible.

Un ejemplo aclara por qué todas esas áreas importan. Un inicio de sesión correcto demuestra que el sistema reconoce a una persona; no demuestra que esa persona solo pueda consultar los datos que le corresponden. La [SaaS Lens de AWS](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/general-design-principles.html) trata el aislamiento, la identidad ligada al tenant, la instrumentación y el onboarding repetible como elementos estructurales de un SaaS.

## Lo que ocurre entre la carga y el resultado

Desde la interfaz, la secuencia parece breve: carga, extracción y normalización, motor Diff, resultados. Para que esos cuatro pasos sean posibles, la aplicación debe validar tipo y tamaño, escanear archivos, preparar texto, tablas y estructura, encaminar las cargas pesadas, mantener historial y renderizar una salida comprensible. La sencillez para el usuario depende, en parte, de que esas responsabilidades queden resueltas detrás de la pantalla.

Volvamos a la fecha, la cifra y la fila del comienzo. En DiffDocs, el verde señala contenido añadido; el amarillo, modificado; el rojo, eliminado; el azul, movido. Cada color ayuda a reconocer el tipo de cambio sin tener que reconstruirlo a partir de dos documentos. El significado de la modificación sigue siendo una decisión del lector.

## Cómo se distribuyeron los 3,5 meses

No hubo una sucesión perfectamente ordenada de fases. Mientras maduraba el motor de comparación, también evolucionaban la interfaz, las colas, el billing y los controles de seguridad. Para reconstruir el trabajo, resulta más útil distinguir siete bloques que dibujar una cronología artificial:

1. **Arquitectura base:** autenticación, esquema de datos, Docker Compose y estructura de API.
2. **Motor Diff:** parsers, normalización, lógica de comparación y renderizado.
3. **Frontend:** React/Vite, carga de archivos y seguimiento de trabajos.
4. **Workers y colas:** Celery, Redis y separación entre cargas normales y pesadas.
5. **Billing:** integración con Lemon Squeezy, webhooks, créditos y reconciliación.
6. **Hardening y QA:** seguridad, smoke tests, SEO, analítica y gates de release.
7. **Producción:** configuración final, validaciones y go-live.

Dos decisiones ilustran las dependencias entre esos bloques. Un XLSX pesado no debía competir en igualdad de condiciones con una comparación ligera; el [routing de tareas de Celery](https://docs.celeryq.dev/en/main/userguide/routing.html) permite dirigir cargas distintas a colas diferentes. Y un checkout visible era solo el comienzo de la facturación: [Lemon Squeezy recomienda validar la firma de los webhooks](https://docs.lemonsqueezy.com/help/webhooks/signing-requests), responder de forma fiable y diseñar un procesamiento recuperable de eventos.

## El calendario y el coste cuentan historias diferentes

¿Cómo dimensionar económicamente una experiencia de este tipo sin convertirla en una promesa de ahorro? En vez de recurrir a una cotización hipotética de agencia o a un supuesto benchmark universal, se puede construir un escenario de personal y explicitar sus supuestos.

En mayo de 2025, el [Bureau of Labor Statistics de EE. UU.](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) reportó medianas anuales de USD 135.980 para desarrolladores de software y USD 104.300 para analistas y testers de QA. Si se consideran **dos desarrolladores y un perfil de QA durante ocho meses**, la operación es sencilla: (2 × 135.980 + 104.300) × 8/12 = **USD 250.840** en salario-equivalente directo. Quedan fuera gestión de producto, UX, DevOps, beneficios, overhead, contratación y margen del proveedor.

Ese escenario dimensiona una distribución posible de responsabilidades; no estima cuánto cobraría una agencia por DiffDocs ni establece que ese equipo hubiera tardado necesariamente ocho meses. El interés de la comparación está en que el proyecto concentró bajo una sola dirección técnica funciones que, con otra organización, suelen repartirse entre varios roles.

Por eso no sería correcto restar USD 140 de USD 250.840 y llamar ahorro al resultado. El primer valor representa desembolso externo incremental real; el segundo, un escenario de salario-equivalente. El tiempo profesional, el equipo y la experiencia que hicieron viable el trabajo también tienen valor económico.

## Cambió la forma de coordinar el trabajo

Un equipo tradicional ofrece especialización, revisión entre pares, continuidad organizacional y capacidad de trabajar en paralelo. Su contrapartida es que cada decisión puede atravesar varias fronteras: diseño, backend, frontend, QA y DevOps. En cada traspaso hay contexto que transmitir, dudas que resolver y acuerdos que mantener.

En DiffDocs, muchos de esos traspasos se redujeron. Conservé la arquitectura y los criterios de aceptación bajo una misma responsabilidad técnica; diferentes modelos y herramientas intervinieron como ejecutores, revisores o aceleradores. La coordinación cambió de forma: parte del intercambio entre personas pasó a expresarse en especificaciones, instrucciones, pruebas y evidencias.

Eso también cambia el lugar donde aparece el error. Una especificación ambigua puede convertirse rápidamente en código ambiguo; un modelo de datos equivocado puede extenderse a numerosos archivos; una prueba superficial puede dar por correcto el comportamiento que precisamente había que corregir. La velocidad aporta valor cuando el circuito conecta especificación, implementación, validación y evidencia.

## Las herramientas fueron cambiando; el propósito permaneció

Al principio predominaban Codex dentro del editor, el copy-paste y la ejecución manual. Después llegaron Skills y MCP; más adelante, CLINE/ROO, la indexación del código con embeddings locales y una estrategia multi-modelo. El flujo de trabajo evolucionó junto con el producto, no antes de empezar.

Mirar esa evolución solo como una lista de herramientas oculta lo más transferible. Estas fueron las capacidades que cambiaron la manera de trabajar:

- **contexto de repositorio:** entender archivos y relaciones sin reexplicar el proyecto en cada turno.
- **herramientas:** leer, editar, ejecutar y validar dentro de un flujo controlado.
- **especialización:** usar modelos distintos cuando la tarea pedía capacidades distintas.
- **continuidad:** disponer de alternativas cuando aparecían límites de tokens, latencia o disponibilidad.
- **auditoría:** no aceptar “terminado” como evidencia suficiente.

Así se entiende mejor el contraste entre los estudios del comienzo: una mejora en una tarea concreta no contradice necesariamente una ralentización en un repositorio maduro. **La IA no aporta un multiplicador fijo de productividad.** Su efecto depende del tipo de tarea, el contexto, la experiencia y la organización del trabajo.

## Seguridad desde el principio: del control a la evidencia

Durante el proyecto se utilizó internamente la etiqueta «Tier 3» para identificar un conjunto avanzado de controles y gates. Era una clasificación de trabajo, no una certificación ni un nivel oficial de NIST, OWASP u otra entidad.

La pregunta práctica era qué controles podían verificarse antes de liberar una versión. [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) recomienda integrar la seguridad durante el ciclo de desarrollo; [OWASP ASVS](https://owasp.org/projects/asvs) proporciona una base para verificar controles técnicos de aplicaciones. En esa dirección, DiffDocs incorporó secret scanning, SAST/DAST, antimalware para archivos, headers de seguridad, endurecimiento de contenedores, generación de SBOM y gates automatizados de release.

Hay una diferencia entre impedir una exposición y saber qué componentes contiene una versión. [GitHub Push Protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) busca bloquear secretos antes de que lleguen al historial del repositorio; la guía de 2025 de [CISA sobre elementos mínimos de SBOM](https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf) enfatiza vincular el inventario de componentes con cada versión o actualización. Ningún control garantiza ausencia de vulnerabilidades. En conjunto, ayudan a reducir puntos ciegos y a decidir sobre un release con evidencias.

## Ejecutar una decisión y tomarla son trabajos distintos

La IA resultó especialmente útil en tareas extensas cuyo resultado podía comprobar: scaffolding, refactors, generación de pruebas, búsqueda en el codebase y documentación, además de configuración, exploración de alternativas y ejecución repetitiva. También facilitó pasar de implementar a auditar sin convocar un equipo distinto para cada transición.

Pensemos otra vez en la fila movida del principio. ¿Qué debe considerar el motor un movimiento en lugar de una eliminación seguida de una adición? La respuesta tiene consecuencias para el resultado que verá el usuario. Lo mismo sucede al decidir cómo aislar tenants, tratar archivos potencialmente maliciosos, separar una carga pesada y fijar las condiciones que bloquean un release. Son decisiones de producto, arquitectura y riesgo.

Esta es la distinción que considero más útil de la experiencia: **la IA redujo el coste de ejecutar decisiones y aumentó el valor de formularlas con claridad y verificarlas con rigor**.

## Un producto real y los límites del caso

DiffDocs dejó de ser un experimento privado. En la versión pública descrita en octubre de 2026, el producto accesible desde navegador ofrecía comparación de DOCX, PDF, XLSX y CSV, créditos de bienvenida, resultados visuales y privacidad por diseño. Puede conocerse en [DiffDocs](https://diffdocs.studios216.com/?lang=es).

Un SaaS funcional no convierte esta forma de trabajo en receta universal. Una aplicación regulada, una disponibilidad contractual estricta, datos extremadamente sensibles o una organización grande pueden requerir más personas, separación de funciones y revisiones independientes. La experiencia amplía lo que una persona técnicamente responsable puede construir, sin sustituir el valor de la especialización.

## Cinco lecciones que me llevo del proyecto

**1. El contexto vale tanto como el modelo.** Si cada tarea empieza por reconstruir las relaciones del repositorio, se pierde parte del tiempo ganado al generar código y aumenta el riesgo de duplicar lógica o olvidar decisiones.

**2. La velocidad sin gates no es productividad.** Un cambio rápido solo se convierte en avance cuando compila, pasa pruebas, respeta seguridad y conserva el contrato del producto. La diferencia entre cerrar un plan y aceptar una funcionalidad es también el asunto de [La IA dijo «terminado». El producto tenía otra opinión](/articles/es/la-ia-dijo-terminado/).

**3. Las herramientas cambian; los contratos sobreviven.** Editor, modelo y proveedor pueden rotar sin que deban desaparecer las especificaciones, las pruebas, la observabilidad ni los criterios de aceptación.

**4. Tener alternativas de proveedor no basta para lograr continuidad.** Un respaldo tiene valor operativo cuando el trabajo y su contexto pueden trasladarse, no cuando simplemente aumenta el número de modelos disponibles.

**5. La arquitectura humana sigue siendo el cuello de botella correcto.** Cuando producir código cuesta menos, conviene dedicar más atención a decidir qué construir, cómo comprobarlo y cuándo no desplegar.

## Conclusión: conservar la responsabilidad

DiffDocs no demuestra que seis personas sean innecesarias ni que USD 140 sustituyan meses de trabajo profesional. Muestra cómo la experiencia de dominio, una arquitectura explícita, agentes de IA, automatización y gates verificables permitieron concentrar un trabajo que en otro modelo habría requerido una estructura mayor.

El proyecto nació de una pregunta sobre documentos: qué cambió y qué significa ese cambio. Al construir el software, encontré una pregunta equivalente sobre el código generado: qué ha cambiado y cómo sabemos que el resultado sigue cumpliendo su propósito. **¿Quién conserva el modelo mental, los criterios y la responsabilidad cuando producir código se vuelve barato?** Para mí, DiffDocs fue una respuesta práctica. Más que el titular de los 3,5 meses, esa es la lección que merece acompañarnos al siguiente proyecto.
