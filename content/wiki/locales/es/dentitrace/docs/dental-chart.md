# Odontograma e historia clínica

El odontograma es un gráfico dental interactivo conectado a la consulta de un paciente. Los profesionales documentan hallazgos por pieza y superficie dental y consultan su historia.

## Modelo de registro dental

- Las denticiones permanente, temporal y mixta permiten representar distintas etapas del desarrollo dental.
- Están disponibles las notaciones FDI y Universal, con conversión entre sistemas.
- La interacción con piezas y superficies admite hallazgos estructurados.
- Los registros de especialidad aportan información pertinente de implantes y endodoncia.
- La documentación protésica y ortodóntica puede representarse en el contexto de odontograma correspondiente.

El profesional elige los hallazgos y confirma la información que se guardará.

## Inicio de una nueva consulta

El odontograma propio de la consulta tiene prioridad: cuando existe, la aplicación lo carga. De lo contrario, la información previa disponible del paciente puede servir de punto de partida para el nuevo registro clínico. Recuperar esa información no sobrescribe la consulta anterior.

Los registros de implantes y endodoncia asociados a la consulta actual contribuyen a la presentación del odontograma. La vista histórica conserva el registro seleccionado en lugar de sustituirlo por un estado clínico posterior.

## Interacción en línea

La versión 1.0.3 consolida mejoras en carga y navegación del odontograma. Los gráficos dentales se reutilizan entre piezas aplicables, las lecturas clínicas independientes pueden avanzar juntas y los valores clínicos predeterminados se recuperan cuando son necesarios. Estos cambios reducen trabajo redundante manteniendo información actualizada al abrir un odontograma.

Consulta [atención clínica](clinical-care.md), [arquitectura](architecture.md) y [calidad de ingeniería y evolución](quality-and-evolution.md).

## Ejemplo: comparar dos atenciones sin sustituir la primera

Imagina dos atenciones ficticias del mismo paciente. En la primera, el profesional registra un hallazgo en una pieza y completa la atención. En la segunda, tiene prioridad el odontograma propio de esa atención; si no existe, el historial puede servir como punto de partida. El profesional revisa los hallazgos actuales y registra los cambios en la nueva atención. Proponer un tratamiento es una decisión distinta de registrar un hallazgo. FDI y Universal identifican la misma pieza; la revisión de una atención anterior debe conservar su contexto. Consulta [documentos e historial](documents-and-history.md).

Este ejemplo explica la continuidad documental, no recomienda diagnósticos ni tratamientos.
