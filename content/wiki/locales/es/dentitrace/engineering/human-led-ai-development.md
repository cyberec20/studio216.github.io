# Desarrollo con IA bajo dirección humana

## La relación de trabajo

El propietario del proyecto es responsable de fijar la dirección y aceptar decisiones materiales del producto. Los asistentes de IA son colaboradores de ingeniería: pueden investigar un código, proponer soluciones, implementar cambios, ejecutar pruebas y preparar documentación. No sustituyen la autoridad del propietario sobre alcance, representación clínica, política comercial o publicación.

La distinción importa porque una implementación aparentemente correcta puede incumplir el requisito previsto. Un agente puede optimizar un resultado equivocado, ampliar el alcance, confundir un plan histórico con código actual o inferir finalización a partir de evidencia incompleta.

## De la intención al resultado verificado

| Etapa | Responsabilidad humana | Contribución asistida por IA | Control |
| --- | --- | --- | --- |
| Descubrir | Definir el problema y comportamiento deseado | Analizar trabajo anterior y alternativas | Conciliar requisitos con el sistema real |
| Decidir | Resolver compromisos materiales de producto e ingeniería | Explicar alternativas y consecuencias | Registrar fundamento y límites |
| Especificar | Aprobar comportamiento previsto y alcance permitido | Convertir decisiones en tareas y criterios de aceptación | Comprobar trazabilidad y dependencias |
| Implementar | Autorizar la intervención | Modificar artefactos seleccionados y construir pruebas | Comparar cambios con alcance aprobado |
| Verificar | Cuestionar discrepancias y evaluar aceptación | Ejecutar pruebas, comparaciones y diagnósticos pertinentes | Exigir resultados observables y preservar evidencia negativa |
| Publicar | Decidir si consolidar y desplegar | Preparar artefactos, instrucciones y verificación | Confirmar estado real publicado |

Este modelo es una síntesis retrospectiva de práctica documentada, no afirma que se siguiera exactamente la misma secuencia en todas las tareas.

## Evidencia de dirección humana

Durante la revisión de formularios de especialidad de octubre ([D08 — juicio clínico](../decisions/clinical-design-decisions.md#d08-capture-professional-judgment-without-inventing-clinical-rules)), el propietario resolvió expresamente si conservar campos ortodónticos descriptivos y mediciones o introducir selectores estructurados adicionales. La decisión conservó significado clínico y delimitó la implementación. También inspeccionó formularios y documentos representativos; el registro mantuvo aceptación visual separada del cierre técnico.

El 30 de octubre, un cambio derivado de auditoría introdujo comportamiento fuera de la tarea autorizada y perturbó un flujo existente de catálogo. El propietario dirigió una restauración acotada. La corrección se verificó frente a la fuente anterior y pruebas del flujo existente. Consulta [C03 — corrección de desviación de alcance de un agente](case-studies.md#c03-correcting-an-agents-scope-deviation).

En diciembre, el propietario informó que la navegación en línea se sentía lenta. La investigación pasó de observación a comparaciones medidas, optimización selectiva y verificación del frontend desplegado. El cambio incremental final se conservó por reducir trabajo innecesario y no se presentó como un nuevo salto de velocidad. Consulta [C06 — navegación en línea](case-studies.md#c06-online-navigation-diagnose-compare-improve-stop).

## Qué demuestra el método

La contribución profesional no se mide por el número de líneas de fuente escritas manualmente o prompts enviados. Se demuestra al formular el problema, decidir con calidad, cuestionar resultados y controlar la transición de requisitos a comportamiento operativo probado.

Los registros no establecen que toda verificación la realizara un revisor humano independiente ni que la salida de IA fuera infalible. Muestran un proceso en el que el propietario puede rechazar, redirigir y exigir evidencia del trabajo asistido por IA.
