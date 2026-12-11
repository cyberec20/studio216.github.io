# Corrección del factor de potencia y estimación de condensadores

El módulo de corrección representa un triángulo de potencias inicial y otro corregido. Las combinaciones de entrada admitidas permiten derivar las potencias aparente y reactiva a partir de la potencia activa, el factor de potencia u otras magnitudes del triángulo.

| Magnitud | Función |
| --- | --- |
| Potencia activa | Potencia eléctrica de referencia entre puntos de operación |
| Factor de potencia inicial y objetivo | Definen los dos triángulos |
| Potencias reactivas inicial y corregida | Su diferencia estima la compensación reactiva requerida |
| Frecuencia y tensión | Datos para estimaciones opcionales de capacitancia |
| Conexión | Monofásica, trifásica en estrella o triángulo en el modelo de cálculo |

Para una carga sintética de 10 kW, un factor de potencia de 0,8 da 7,5 kVAR; uno de 0,95 da aproximadamente 3,29 kVAR. La diferencia es de unos 4,21 kVAR. Es un cálculo independiente del triángulo, no una especificación de banco de condensadores.

La pantalla está sujeta a control de acceso. Las características nominales de los equipos, la conmutación, los armónicos y los requisitos de protección requieren una evaluación separada. Consulta [potencia y corriente](power-and-current.md) y [proyectos y acceso](projects-and-access.md).
