# Calculadora simplificada de corriente de cortocircuito

WattsWise estima la corriente de falla en los terminales de la fuente mediante la potencia aparente, tensión, sistema de fases e impedancia porcentual. El modelo admite relaciones directas e inversas entre corriente nominal y corriente de falla.

## Modelo y ejemplo

Para una fuente monofásica, la corriente nominal se obtiene multiplicando los kVA por 1.000 y dividiendo por la tensión. Para una fuente trifásica equilibrada, el divisor es la raíz cuadrada de tres multiplicada por la tensión entre líneas. En ambos casos, la corriente de falla es la corriente nominal multiplicada por 100 y dividida por el porcentaje de impedancia.

Para una fuente trifásica equilibrada idealizada de 100 kVA, 400 V y 5 % de impedancia, la aritmética da unos 144,34 A de corriente nominal y 2,89 kA de corriente de falla. Es un ejemplo de fórmula simplificada, no un estudio de cortocircuito de una instalación.

La tensión y la potencia aparente se comparten con las demás herramientas eléctricas. La corrección histórica conservó exactamente el ancla de potencia aparente al modificar la tensión. El modelo no es un análisis completo de red: la impedancia aguas arriba y de los conductores, el tipo de falla, el aporte de motores y la protección pueden modificar el resultado. Consulta el [caso de consistencia de cálculo](../engineering/case-studies.md#c03-preserving-electrical-context-across-modules).

## ¿Dónde es aplicable la estimación?

La estimación simplificada en terminales de la fuente no calcula la corriente de falla en una carga cualquiera aguas abajo. Por ejemplo, la impedancia del alimentador puede alterar la corriente de falla disponible en su extremo. Esto requiere análisis adicional fuera del alcance de este modelo. No utilices el ejemplo para seleccionar equipos de protección sin las comprobaciones de ingeniería pertinentes.
