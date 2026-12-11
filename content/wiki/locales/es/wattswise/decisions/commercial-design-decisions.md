# Decisiones de acceso comercial y proyectos locales

## D09 — Conservar el contexto local y hacer explícito el intercambio de proyectos

**Contexto.** El plan original describía un cuaderno técnico para reducir la introducción repetida.

**Elección.** Usar Hive para el estado de sesión local y serialización JSON con mecanismos nativos de compartir y seleccionar archivos para el intercambio.

**Compromiso y resultado.** Los archivos explícitos favorecen portabilidad sin constituir un repositorio gestionado en la nube. La fuente acredita el mecanismo, no compatibilidad con todos los formatos históricos. Consulta [proyectos y acceso](../docs/projects-and-access.md).

## D10 — Separar uso básico, acceso temporal y derechos de acceso de pago

**Contexto.** Los planes de desarrollo incorporaron por etapas el acceso recompensado y la gestión de compras PRO.

**Elección.** Mantener las comprobaciones de acceso separadas de las matemáticas principales. Algunas pantallas y modos utilizan acceso temporal o estado PRO; el intercambio de proyectos se presenta como capacidad PRO.

**Compromiso y resultado.** Los cambios de acceso requieren tratamiento deliberado de la interfaz y servicios externos. La implementación respalda el mecanismo, no la ejecución comercial actual en vivo.
