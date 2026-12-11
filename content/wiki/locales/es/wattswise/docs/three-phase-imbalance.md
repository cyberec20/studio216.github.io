# Desequilibrio de corriente trifásica y componentes simétricas

WattsWise implementa un modelo de desequilibrio de corriente basado en magnitudes y otro avanzado basado en fasores. Ambas descripciones no son intercambiables.

## Modo simple

El motor calcula la corriente media, la desviación absoluta máxima respecto a esa media y la desviación porcentual. Para 90 A, 100 A y 110 A, la aritmética independiente da una media de 100 A y una desviación del 10 %.

## Modo avanzado

El cálculo añade un ángulo de fase a cada corriente, construye fasores complejos y aplica una transformación de componentes simétricas con un operador de 120 grados. Devuelve las magnitudes de secuencia positiva, negativa y cero, y la relación de negativa a positiva cuando la secuencia positiva no es cero.

Las categorías orientativas del modelo no determinan el estado del equipo. Un resultado cero no demuestra equilibrio si las entradas o los denominadores son inválidos. El modo avanzado está sujeto a condiciones de acceso. Consulta [arquitectura](architecture.md) y [responsabilidades profesionales](trust-and-responsibilities.md).
