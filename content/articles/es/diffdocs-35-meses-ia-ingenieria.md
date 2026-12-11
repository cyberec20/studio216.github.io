# DiffDocs en 3,5 meses: qué aceleró la IA y qué siguió exigiendo ingeniería

El problema es familiar: si la IA hiciera más rápido a todo desarrollador, en cualquier proyecto, el debate ya estaría resuelto. No lo está. Un experimento controlado de [Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/) encontró un resultado llamativo: con GitHub Copilot, una tarea concreta de programación terminó un 55,8 % más rápido. Un ensayo de [METR con desarrolladores experimentados](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf) encontró lo contrario en repositorios maduros: con herramientas de IA permitidas, el tiempo aumentó un 19 %. En 2026, METR señaló una limitación: muchos desarrolladores evitaban participar si debían trabajar sin IA. La nueva muestra impedía estimar limpiamente el efecto actual.

Ese contraste hace más interesante el caso de DiffDocs. Más que preguntarnos cuánto acelera la IA, conviene preguntarnos **qué acelera y en qué condiciones**. Cuando dominio, arquitectura, pruebas y decisiones permanecen bajo una responsabilidad clara, la IA puede comprimir trabajo que antes exigía más coordinación, más manos o más calendario.

DiffDocs pasó de una necesidad concreta a un SaaS funcional en **3,5 meses**. Durante su desarrollo, el desembolso externo registrado fue de unos **USD 140**. La primera mide tiempo; la segunda, desembolso externo.

## El problema no era escribir código

Comparar documentos a mano parece sencillo hasta que el trabajo importa. Imagina dos versiones de un contrato, una especificación técnica, una hoja de cálculo o un informe. Una fecha cambia, una cifra ya no coincide, una cláusula desaparece, una fila se mueve. Una fecha puede afectar un plazo; una cifra, un presupuesto. Cambios pequeños, consecuencias potencialmente grandes.

La revisión manual obliga a mantener dos contextos a la vez: **qué cambió y qué significa ese cambio**. En todos esos casos, cambia el formato, no la carga cognitiva. Por eso DiffDocs nació alrededor de una idea más concreta que “hacer un diff”: reducir el ruido de la comparación y devolver diferencias que puedan revisarse con contexto. La versión pública actual admite [DOCX, PDF, XLSX y CSV](https://diffdocs.studios216.com/?lang=es), y utiliza una narrativa visual consistente para distinguir contenido añadido, modificado, eliminado y movido.

El producto visible era solo una parte del trabajo. Recibir un archivo no equivale a terminar su comparación: había que gestionar almacenamiento temporal, procesamiento en segundo plano y correos transaccionales, además del acceso y la facturación. Para mantener el servicio en marcha hacían falta seguridad, observabilidad, pruebas y despliegue. Ahí empieza la diferencia entre un script que funciona y un SaaS que puede operar.

## Lo que se construyó realmente

El motor Diff era el núcleo. A su alrededor se construyeron las funciones necesarias para comparar, entregar resultados y mantener el servicio:

- **ingesta y comparación documental:** DOCX, PDF, XLSX y CSV; extracción, normalización y detección de cambios.
- **procesamiento asíncrono:** tareas en segundo plano, con colas diferenciadas para cargas normales y pesadas.
- **frontend reactivo:** carga de archivos, seguimiento de trabajos y resultados renderizados; el usuario puede seguir el proceso mientras se ejecuta en segundo plano.
- **multi-tenancy y acceso:** usuarios, organizaciones, permisos y aislamiento de datos.
- **billing:** créditos, checkout, webhooks y reconciliación.
- **seguridad y QA:** análisis estático y dinámico, escaneo de secretos, antimalware en uploads, endurecimiento de contenedores, smoke tests y gates de release.
- **operación:** analítica, SEO, observabilidad y despliegue reproducible.

Pensemos en dos organizaciones: pueden compartir plataforma, pero sus documentos deben permanecer separados. La [SaaS Lens de AWS](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/general-design-principles.html) trata el aislamiento, la identidad ligada al tenant, la instrumentación y el onboarding repetible como elementos estructurales. En términos simples: **reconocer quién entra no basta; hay que controlar a qué puede acceder**.

## ¿Qué significan realmente 3,5 meses?

Los 3,5 meses abarcan etapas que se solaparon. Mientras maduraba el motor de comparación, también cambiaban la interfaz, las colas, el billing y los controles de seguridad. Se pueden distinguir siete bloques:

1. **Arquitectura base:** autenticación, esquema de datos, Docker Compose y estructura de API.
2. **Motor Diff:** parsers, normalización, lógica de comparación y renderizado.
3. **Frontend:** React/Vite, carga de archivos y seguimiento de trabajos.
4. **Workers y colas:** Celery, Redis y separación entre cargas normales y pesadas.
5. **Billing:** integración con Lemon Squeezy, webhooks, créditos y reconciliación.
6. **Hardening y QA:** seguridad, smoke tests, SEO, analítica y gates de release.
7. **Producción:** configuración final, validaciones y go-live.

Separar colas busca evitar que las cargas pesadas retrasen las ligeras. El [enrutamiento de tareas de Celery](https://docs.celeryq.dev/en/main/userguide/routing.html) permite asignar cada tipo de trabajo a una cola: en DiffDocs, un XLSX pesado no debía competir de la misma manera que una comparación ligera.

El billing tampoco terminaba en “mostrar un checkout”. La [validación de firmas de los webhooks de Lemon Squeezy](https://docs.lemonsqueezy.com/help/webhooks/signing-requests) ayuda a comprobar su procedencia; también hacían falta respuestas fiables y procesamiento recuperable. Si falla la recepción de un evento, el cobro no necesariamente ha fallado.

## ¿Qué muestra realmente la comparación económica?

Pongamos los 3,5 meses en perspectiva con un escenario hipotético: un equipo con responsabilidades repartidas. Separemos salarios, gastos generales, margen del proveedor y desembolso externo.

Para calcular ocho meses de salarios de tres perfiles, usemos las medianas anuales. En mayo de 2025, el [Bureau of Labor Statistics de EE. UU.](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) reportó medianas anuales de USD 135.980 para desarrolladores de software y USD 104.300 para analistas y testers de QA. Solo **dos desarrolladores más un perfil de QA durante ocho meses** representan aproximadamente **USD 250.840 en salarios directos equivalentes**, sin contar producto, UX, DevOps, prestaciones, gastos generales, contratación ni margen del proveedor.

El cálculo ilustra la escala del trabajo, no el precio que cobraría una agencia por DiffDocs. **El proyecto concentró en una sola dirección técnica funciones que, en otro modelo organizativo, suelen distribuirse entre varios roles**.

Los **USD 140 registrados** representan el desembolso externo durante el desarrollo completo de DiffDocs. A esa cifra habría que sumar el valor del tiempo profesional, el coste del hardware, la electricidad y la conectividad, y la experiencia acumulada que hizo posible su implementación.

## Lo que cambió no fue solo la velocidad: fue la topología de coordinación

El modelo tradicional tiene ventajas reales: especialización, revisión entre pares, continuidad organizacional y capacidad para trabajar en paralelo. Cuantas más manos atraviesa una decisión, más importante es transmitir su contexto. Sigue el recorrido de una decisión de producto: diseño, backend, frontend, QA, DevOps y, finalmente, producción. En cada traspaso, el reto es que la intención de quien toma la decisión llegue intacta a quien la implementa o verifica.

DiffDocs redujo esos traspasos: quien formulaba una decisión podía revisar su implementación. La dirección técnica conservaba la arquitectura y los criterios de aceptación; distintos modelos y herramientas asumían tareas de ejecución, revisión o apoyo. Esa estructura no elimina la ingeniería: **concentra la responsabilidad de ingeniería**.

Si la especificación es ambigua, un agente puede producir código ambiguo con gran velocidad. Si el modelo de datos está mal, puede propagar el error a más archivos. Si una prueba superficial confirma el comportamiento equivocado, la automatización solo hace que el error llegue antes. La productividad útil aparece cuando el circuito se cierra: especificación, implementación, validación y evidencia.

## El stack de IA evolucionó durante el proyecto

El cambio no ocurrió de golpe: el flujo pasó del trabajo manual al asistido por herramientas y contexto. En la primera etapa predominaban Codex dentro del editor, copy-paste y ejecución manual. Después llegaron Skills y MCP; más tarde, CLINE/ROO, indexación de código con embeddings locales y una estrategia multi-modelo para evitar un único cuello de botella.

La lección no está en congelar los nombres de las herramientas —cambian demasiado rápido—, sino en observar qué capacidades modificaron realmente el trabajo:

- **contexto de repositorio:** entender archivos y relaciones sin reexplicar el proyecto en cada turno.
- **herramientas:** leer para comprender, editar para implementar, ejecutar y validar para comprobar.
- **especialización:** elegir el modelo según la tarea y la capacidad que esta exige.
- **continuidad:** disponer de alternativas para seguir trabajando cuando aparecían límites de tokens, latencia o disponibilidad.
- **auditoría:** no aceptar “terminado” como evidencia suficiente.

Volvamos al contraste entre Microsoft y METR. En una tarea delimitada importa la solución; en un repositorio maduro, también las dependencias afectadas. **La IA no aporta una tasa fija de productividad.** El efecto depende de la tarea, el contexto, la experiencia y el flujo de trabajo.

## Seguridad integrada al desarrollo: controles verificables antes del release

La seguridad no se dejó para el final. En DiffDocs, una parte del trabajo consistió en integrar **controles verificables antes del release**, de modo que la validación de seguridad formara parte del ciclo de desarrollo y no un chequeo tardío.

En lugar de depender de una sola revisión final, el proyecto incorporó prácticas en línea con referencias ampliamente reconocidas, como [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) y [OWASP ASVS](https://owasp.org/projects/asvs). Entre ellas estuvieron el **secret scanning**, análisis **SAST/DAST**, antimalware para archivos subidos, **hardening** de contenedores, inventario **SBOM**, headers de seguridad y **gates automatizados** previos al release.

El objetivo era reducir riesgos y conservar evidencia de los controles ejecutados. Una prueba informa del resultado; un gate usa ese resultado para decidir si la publicación puede avanzar.

Algunos controles tienen una razón operacional muy concreta. [GitHub Push Protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) busca bloquear secretos antes de que entren en el repositorio; la guía 2025 de [CISA sobre elementos mínimos de SBOM](https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf) enfatiza mantener inventarios de componentes por versión o actualización. Uno ayuda a proteger lo que entra en el repositorio; el otro, a entender mejor lo que sale en cada release. Juntos reducen puntos ciegos, aunque no garantizan por sí solos la ausencia de vulnerabilidades.

## Entre “Upload” y “Diff” hay más ingeniería de la que parece

Para el usuario, la interfaz resume el proceso en cuatro pasos: carga, extracción y normalización, motor Diff, resultados. Lo que permite al usuario centrarse en la revisión ocurre detrás de esos cuatro pasos: el sistema valida tipo y tamaño, escanea archivos, prepara texto, tablas y estructura, encola cargas pesadas, mantiene el historial y renderiza las diferencias para entregar un resultado comprensible.

Ese es también el motivo de los cuatro colores: el verde señala lo añadido; el amarillo, lo modificado; el rojo, lo eliminado; el azul, lo movido. La máquina facilita encontrar el cambio. El lector decide qué significa.

## Lo que la IA sí aceleró —y lo que siguió necesitando dueño

La IA ayudó especialmente en tareas extensas pero verificables: generación de estructuras iniciales (scaffolding), refactorización, pruebas, búsqueda en el código, documentación, configuración y exploración de alternativas. También facilitó la ejecución repetitiva. Implementar un cambio y comprobar que cumplía lo pedido eran tareas distintas que podían alternarse sin convocar otro equipo.

Ahora bien, ¿cuándo una fila debe aparecer como movida y no como eliminada y añadida? Si conserva su contenido y solo cambia su posición, tratarla como movida puede aportar más contexto a la revisión. Reconocer un movimiento preserva la relación entre dos versiones; detectar una eliminación y una adición por separado puede ocultarla. A esa decisión se sumaban las de aislamiento, seguridad de archivos, asignación de colas y autorización de publicación. Esas decisiones eran arquitectura, producto y riesgo, no simple escritura de código.

Ahí está la tesis que sobrevivió mejor al paso del tiempo: **la IA redujo el coste de ejecutar decisiones, pero aumentó la importancia de formularlas bien y verificarlas mejor**.

## El resultado hoy

DiffDocs dejó de ser un experimento privado y funciona como un producto accesible desde navegador. La página pública permite comparar DOCX, PDF, XLSX y CSV; ofrece créditos de bienvenida, resultados visuales y una política de privacidad por diseño. Para ver cómo esas decisiones llegan a la interfaz, puedes probar [DiffDocs](https://diffdocs.studios216.com/?lang=es).

La capacidad individual se amplió, pero el tamaño del equipo también depende de las obligaciones y los riesgos de cada producto. En proyectos con regulación estricta, alta disponibilidad contractual, datos extremadamente sensibles o grandes organizaciones, la especialización, la separación de funciones y las revisiones independientes pueden seguir exigiendo equipos más amplios.

## Cinco lecciones que valieron más que cualquier modelo concreto

**1. El contexto vale tanto como el modelo.** Un agente brillante que desconoce el repositorio vuelve a preguntar, duplica lógica y pierde decisiones anteriores.

**2. La velocidad sin gates no es productividad.** Un cambio solo cuenta cuando compila, pasa pruebas, respeta seguridad y mantiene el contrato del producto. Esa diferencia entre ejecutar y aceptar una tarea la exploro también en [La IA dijo «terminado». El producto tenía otra opinión](/articles/es/la-ia-dijo-terminado/).

**3. Las herramientas cambian; los contratos sobreviven.** Editor, modelo y proveedor pueden rotar. Deben permanecer las especificaciones para orientar, los tests para comprobar, la observabilidad para supervisar y los criterios para aceptar.

**4. Un backup de proveedor es continuidad operativa, no colección de modelos.** La redundancia solo sirve si el trabajo puede migrar sin reconstruir todo el contexto.

**5. La arquitectura humana sigue siendo el cuello de botella correcto.** Cuando el coste de producir código baja, aumentan el valor de decidir qué construir, cómo comprobarlo y cuándo no desplegar.

## Conclusión

DiffDocs muestra cómo la experiencia de dominio, la arquitectura explícita, los agentes de IA, la automatización y los gates verificables permitieron concentrar un trabajo que, bajo otro modelo, habría requerido una estructura mucho mayor.

La pregunta interesante ya no es “¿puede la IA escribir el código?”. Medir la cantidad de código sirve de poco sin comprobar si responde a lo que el producto necesita. La diferencia entre un producto y una pila de archivos está en una pregunta más exigente: **¿Quién conserva el modelo mental, los criterios y la responsabilidad cuando el código se vuelve barato de producir?** DiffDocs fue una respuesta práctica a esa pregunta. El producto puede verse y probarse; lo transferible a otros proyectos son las decisiones de arquitectura, sus límites y cómo se verificaron.
