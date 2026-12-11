# Arquitectura e interacción de componentes

DentiTrace combina una interfaz basada en navegador, un servicio de aplicación, datos clínicos y de gestión persistentes, y procesamiento separado para las tareas documentales y en segundo plano admitidas. Esta es la arquitectura conceptual del producto publicado.

## Componentes principales

| Componente | Responsabilidad |
| --- | --- |
| Interfaz web | Presenta el espacio de la clínica, historias de pacientes, formularios, odontograma, agenda, finanzas y documentos |
| Servicio de aplicación | Coordina las operaciones autorizadas del dominio, la validación y las reglas de negocio |
| Datos clínicos y de gestión | Mantiene información de pacientes, consultas, agenda, tratamientos, membresía y finanzas |
| Procesamiento documental y en segundo plano | Produce documentos clínicos admitidos y coordina trabajo aparte de la interacción ordinaria |
| Almacenamiento de archivos | Conserva recursos admitidos y archivos documentales en su contexto de clínica |
| Integración comercial | Conecta la compra de suscripciones y el acceso confirmado con la clínica seleccionada |

React y TypeScript proporcionan la interfaz web; Python y FastAPI, los servicios de aplicación; PostgreSQL mantiene datos estructurados; Redis y Celery coordinan el trabajo en segundo plano. El sistema se entrega mediante servicios en contenedores.

## Relaciones conceptuales entre componentes

```
Profesional / equipo de clínica
           |
       Interfaz web
           |
    Servicio de aplicación
       /     |      \
 Registros  Procesamiento  Integración
 clínicos   documental     de suscripciones
    |         |
 Datos       Archivos
 estructurados admitidos
```

El diagrama describe relaciones funcionales, no una topología de red: las operaciones clínicas se realizan en el contexto de la clínica y el registro correspondientes, mientras que el procesamiento documental utiliza la información clínica registrada y los recursos admitidos. La suscripción determina el acceso comercial independientemente de los pagos de tratamientos.

## Flujos de información

### Registrar la atención clínica

El profesional selecciona la clínica, el paciente y la consulta. La interfaz recupera información pertinente y envía cambios autorizados al servicio de aplicación. La información clínica guardada forma parte del registro de consulta y sustenta las vistas documentales asociadas.

### Revisar información previa

La historia del paciente aporta contexto a una nueva consulta. Los formularios compatibles recuperan información anterior para revisión profesional; las vistas históricas mantienen su propio contexto de registro. Recuperar información ayuda a decidir de nuevo, mientras la historia conserva una decisión anterior.

### Coordinar un equipo

La membresía de clínica y las invitaciones de sesión definen participantes y trabajo permitido. Los formularios clínicos y las vistas de agenda reciben información de cambios pertinentes y actualizan su vista cuando corresponde. Los cambios enviados se evalúan en su contexto de registro.

### Producir documentos

El flujo documental combina información clínica pertinente, presentación de la clínica y contexto profesional registrado. Los PDF admitidos pueden generarse y recuperarse mediante la aplicación. El procesamiento separado ayuda a mantener la capacidad de respuesta durante el trabajo documental.

### Gestionar acceso comercial

La suscripción sigue un flujo comercial distinto de los pagos de tratamientos. Los pagos verificados determinan el período de acceso aplicable a la clínica.

## Principios de ingeniería

- **Contexto antes que datos:** la clínica y el paciente o consulta seleccionados definen el espacio de trabajo.
- **Fidelidad histórica:** conservar el contexto capturado de registros históricos.
- **Actualidad con eficiencia:** recuperar información cuando se necesita, reutilizar trabajo equivalente cuando corresponde y evitar aplicar respuestas obsoletas.
- **Responsabilidades separadas:** las finanzas de atención, suscripciones, documentos clínicos y agenda tienen responsabilidades distintas.

Estos principios describen comportamiento publicado, no una configuración de despliegue ni una certificación normativa.

Consulta [atención clínica](clinical-care.md), [colaboración](collaboration.md) y [calidad de ingeniería y evolución](quality-and-evolution.md).

## Sigue el recorrido de un registro clínico

El paciente aporta el contexto de una atención. Esta agrupa el odontograma, los formularios clínicos y la información del tratamiento. Los documentos compatibles presentan la información registrada de esa atención. Al revisar una visita anterior, importa más el contexto histórico del registro que las preferencias actuales de presentación. Consulta [documentos e historial](documents-and-history.md) para conocer las consecuencias prácticas.
