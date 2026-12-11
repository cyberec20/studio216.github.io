# Referencia de conductores AWG, kcmil y sistema métrico

La pantalla de conductores utiliza una referencia seleccionada, no un motor general de dimensionamiento de cables. Un identificador de conductor relaciona etiquetas AWG o kcmil, etiquetas métricas de referencia, área nominal real, resistencia y reactancia.

## Referencia nominal y área física

La etiqueta métrica no equivale necesariamente al área transversal real de un conductor AWG. Por ejemplo, la referencia interna asocia 12 AWG (aproximadamente 3,31 milímetros cuadrados) con una etiqueta métrica nominal de 4 milímetros cuadrados. Es una correspondencia de referencia, no una equivalencia exacta demostrada.

La referencia utiliza la resistencia del cobre a la temperatura indicada y la reactancia a 60 Hz. Caída de tensión puede recuperar esos valores y ajustar la reactancia a 50 Hz. La construcción real del conductor y su instalación pueden diferir.

La pantalla conciliada está sujeta a control de acceso, a diferencia de la propuesta inicial de una herramienta de conversión sin restricciones. No se acredita el dimensionamiento automático conforme a normativa ni una garantía de ampacidad. Consulta [caída de tensión](voltage-drop.md) y [decisiones de alcance](../decisions/product-vision-and-scope.md).

## Cómo utilizar la referencia

Lee el identificador AWG o kcmil y su área nominal por separado de la referencia métrica. Al utilizar resistencia o reactancia en un cálculo, comprueba temperatura de referencia, frecuencia, material y unidades. No sustituyas el área física ni una determinación de ampacidad por una referencia métrica redondeada.
