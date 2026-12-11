# Calculadora de consumo y coste de energía

La herramienta estima la energía total de varias entradas de equipos. Multiplica cantidad, potencia en kW y horas de funcionamiento de cada entrada positiva, suma los resultados y aplica una tarifa común por kWh.

| Entrada | Significado |
| --- | --- |
| Cantidad | Número de unidades equivalentes |
| Potencia (kW) | Demanda supuesta por unidad |
| Horas | Duración del período elegido |
| Tarifa | Coste por kWh en el contexto monetario del usuario |

Dos cargas de 1,5 kW durante cuatro horas representan un consumo estimado de 12 kWh (2 × 1,5 × 4); una carga de 0,5 kW durante dos horas añade 1 kWh. El total es de 13 kWh. Con una tarifa de 0,15 por kWh, 13 × 0,15 da un coste estimado de 1,95 unidades monetarias.

La herramienta no modela todas las estructuras tarifarias ni sustituye la medición. Los cargos por demanda, tarifas variables, ciclos de trabajo e impuestos pueden requerir un tratamiento separado. El módulo está sujeto a control de acceso. Consulta [proyectos y acceso](projects-and-access.md).
