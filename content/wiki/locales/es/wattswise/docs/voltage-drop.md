# Cálculos de caída de tensión en CA y CC

WattsWise estima la pérdida de tensión en un conductor a partir de la corriente, longitud de ida, resistencia, reactancia, tensión de alimentación y sistema de fases. La entrada manual de impedancia y el modo condicionado de conductor de referencia son dos formas distintas de proporcionar datos al modelo.

| Entrada | Significado |
| --- | --- |
| Tensión y corriente | Contexto eléctrico compartido |
| Distancia | Longitud de ida en metros |
| R y X | Resistencia y reactancia en ohmios por kilómetro |
| Factor de potencia y sistema de fases | Relación en CA o modo CC |

## Modelo de cálculo

El componente que prepara las entradas convierte ohmios/km a ohmios por mil pies, unidad del motor; la longitud se convierte desde metros de forma coherente. En CA, multiplica la corriente y la longitud de ida por el término de impedancia: resistencia por el factor de potencia más reactancia por el seno del ángulo de dicho factor. Multiplica el resultado por dos en monofásico o por la raíz cuadrada de tres en trifásico equilibrado, con unidades coherentes. En CC se utiliza el término resistivo de ida y vuelta. La pantalla muestra la pérdida de tensión y su porcentaje.

Para un circuito monofásico de CA de 230 V, 10 A, 20 m de longitud de ida, factor de potencia unitario y R = 5 ohmios/km, la aritmética independiente da 2 V, aproximadamente 0,87 %. El modo de conductor de referencia utiliza la tabla interna de cobre y ajusta la reactancia entre 50 y 60 Hz.

El material, la temperatura y las condiciones reales de instalación pueden variar. La caída de tensión no determina la ampacidad, la protección ni el cumplimiento normativo. Consulta [conductores](conductors.md) y [preajustes y unidades](presets-and-units.md).

## Ejemplo resuelto: caída de tensión trifásica equilibrada

Supón una alimentación de 400 V entre líneas, 20 A, longitud de ida de 50 m, R = 2 ohmios/km, X = 0,08 ohmios/km y factor de potencia inductivo de 0,8. El seno del ángulo del factor de potencia es 0,6.

| Paso | Cálculo independiente |
| --- | --- |
| Convertir longitud | 0,05 km |
| Término de impedancia | 2 × 0,8 + 0,08 × 0,6 = 1,648 ohmios/km |
| Caída de tensión | √3 × 20 × 0,05 × 1,648 ≈ 2,85 V |
| Porcentaje | 2,8544 / 400 × 100 ≈ 0,714 % |

Si únicamente aumenta la corriente a 25 A, con las mismas hipótesis se obtiene aproximadamente 3,57 V o 0,892 %. Revisa la corriente compartida y las demás entradas de la aplicación. Es una ilustración independiente de la fórmula, no una medición de campo, un resultado observado en un dispositivo ni una determinación de cumplimiento.
