# Persistencia local, archivos de proyecto y acceso

La implementación de referencia guarda una sesión de cálculo local mediante Hive, permitiendo conservar el contexto técnico anterior.

## Intercambio de proyectos

En el menú lateral, **PRO Tools (Herramientas PRO)** contiene **Save Project (Guardar proyecto)** y **Load Project File (Cargar archivo de proyecto)**. Guardar serializa el estado compartido en un archivo JSON y abre el menú nativo de compartir; cargar utiliza el selector de archivos del dispositivo. La carga sustituye el estado compartido de cálculo. No es sincronización automática en la nube ni un repositorio multiusuario administrado.

## Modelo de acceso

El código fuente inspeccionado distingue los cálculos básicos de las funciones condicionadas por el estado PRO y el acceso temporal recompensado. Potencia y Cortocircuito no tienen la restricción de pantalla avanzada presente en otras herramientas; Caída de tensión manual y Desequilibrio simple tienen límites de acceso distintos de sus modos avanzados. Referencia de conductores, Ocupación de ductos, Consumo de energía, Diagnóstico de aislamiento y Corrección del factor de potencia tienen controles de acceso a nivel de pantalla. El intercambio de proyectos se presenta como herramienta PRO.

Para consultar las ofertas disponibles, utiliza **Upgrade to PRO (Actualizar a PRO)** o **Manage subscription (Gestionar suscripción)** en la aplicación instalada. La [página oficial de WattsWise](https://studios216.com/wattswise/es/) describe el producto y la [ficha de Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) es el destino directo de instalación. Las ofertas, elegibilidad y disponibilidad de anuncios pueden variar. Las compras, restauraciones y anuncios reales no formaron parte de la verificación controlada. Consulta [diseño comercial](../decisions/commercial-design-decisions.md).

## Retoma un cálculo con el contexto correcto

| Acción | Efecto |
| --- | --- |
| Volver a abrir la aplicación | Inspeccionar la sesión local conservada |
| Save Project, cuando esté disponible | Crear una instantánea JSON del estado para compartir o guardar |
| Load Project File, cuando esté disponible | Sustituir el estado de cálculo compartido por el proyecto seleccionado |

Revisa valores y unidades después de cargar. Un archivo de proyecto no equivale a sincronización en la nube ni a un registro de ingeniería aprobado.
