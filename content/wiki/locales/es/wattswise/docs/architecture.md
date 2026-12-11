# Arquitectura de cálculo con estado compartido

WattsWise separa interfaz, coordinación de cálculos y lógica matemática mediante Flutter y Riverpod. Las reglas originales del proyecto describen esta organización como un almacén de datos compartido y coordinadores específicos de cada módulo.

| Componente | Responsabilidad |
| --- | --- |
| Interfaz móvil | Recibir las modificaciones del usuario y mostrar resultados |
| Proveedores de módulo | Seleccionar objetivos, coordinar el estado e invocar cálculos |
| Estado compartido del sistema | Mantener el contexto eléctrico y entradas y salidas de los módulos |
| Motor de cálculo | Implementar las relaciones principales de las fórmulas eléctricas |
| Persistencia local | Conservar sesiones y admitir serialización |
| Servicios de referencia y acceso | Proporcionar datos de preajustes y conductores y determinar acceso condicionado |

## Flujo de información

Una modificación del usuario llega al proveedor del módulo. Este elige un ancla, obtiene los valores necesarios, invoca el motor y actualiza el estado compartido. Los proveedores relacionados detectan cambios en las dependencias seleccionadas y actualizan sus cálculos. Esto no implica que todos los campos se recalculen globalmente en una sola transacción.

Flutter presenta las pantallas, GoRouter define la navegación y Hive proporciona persistencia local. Los proveedores siguen realizando transformaciones propias de la interacción, incluida la eficiencia y la conversión de unidades; separar el motor principal no implica aislamiento matemático completo.

Consulta [decisiones de arquitectura de cálculo](../decisions/calculation-architecture.md) y [verificación](../engineering/verification-and-regression.md).

## Sigue un cambio entre cálculos

Comienza con tensión, corriente y factor de potencia conocidos en la herramienta de potencia. Al pasar a caída de tensión, las magnitudes compartidas aportan contexto; distancia e impedancia son entradas adicionales. Si modificas la corriente de carga, comprueba qué magnitudes se recalculan y revisa las hipótesis de la siguiente herramienta. El contexto compartido reduce la introducción repetida de datos, pero no elimina la necesidad de verificarlos. Consulta [potencia y corriente](power-and-current.md) y [caída de tensión](voltage-drop.md).
