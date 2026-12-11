# Calculadora de potencia y corriente eléctrica

La pantalla de potencia relaciona tensión (V), corriente (A), potencia activa (kW), potencia reactiva (kVAR), potencia aparente (kVA) y factor de potencia para cálculos monofásicos y trifásicos equilibrados. El campo editado determina qué magnitud se conserva.

| Magnitud editada | Implementación de referencia |
| --- | --- |
| Tensión | Conservar la potencia aparente y recalcular la corriente |
| Corriente | Reconstruir las potencias aparente, activa y reactiva |
| Potencia activa | Reconstruir el triángulo y la corriente mediante el factor de potencia |
| Potencia reactiva | Derivar la potencia activa y el factor de potencia a partir de la aparente |
| Potencia aparente | Recalcular la corriente y las demás potencias |
| Factor de potencia | Recalcular las potencias activa y reactiva manteniendo la potencia aparente |

## Modelo y ejemplo ilustrativo

La potencia aparente en kVA es la tensión multiplicada por la corriente y dividida por 1.000, con un factor de raíz cuadrada de tres en sistemas trifásicos equilibrados. Con eficiencia unitaria, la potencia activa equivale a la aparente multiplicada por el factor de potencia; la reactiva se deriva del triángulo de potencias.

Para un circuito trifásico equilibrado de 400 V entre líneas, 10 A y factor de potencia 0,8 con eficiencia unitaria, un cálculo aritmético independiente da 6,93 kVA, 5,54 kW y 4,16 kVAR. El ejemplo ilustra la fórmula, no un resultado observado en un dispositivo. La eficiencia introduce reglas adicionales de interacción que no deben suponerse uniformes en todas las pantallas.

Consulta [caída de tensión](voltage-drop.md), [corrección del factor de potencia](power-factor-correction.md) y el [artículo sobre el triángulo de potencias bidireccional](https://studios216.com/articles/es/triangulo-de-potencia-bidireccional/).

## Cuando la potencia nominal del motor no es la potencia eléctrica de entrada

La potencia mecánica de salida y la potencia eléctrica de entrada de un motor son distintas si la eficiencia es inferior a uno. Antes de introducir kW, establece qué representa el dato y qué entrada espera la pantalla. Para ilustrar la diferencia, consulta el [artículo sobre el triángulo de potencia bidireccional](https://studios216.com/articles/es/triangulo-de-potencia-bidireccional/). No presupongas que todas las pantallas interpretan la eficiencia del mismo modo.
