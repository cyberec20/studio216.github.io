# Preguntas frecuentes sobre WattsWise

## ¿Dónde puedo instalar WattsWise?

Utiliza la [ficha de WattsWise en Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) para instalar la aplicación Android o la [página oficial del producto](https://studios216.com/wattswise/es/) para conocer sus funciones.

## ¿Qué es WattsWise?

Una aplicación Android de cálculo eléctrico con herramientas conectadas de potencia, caída de tensión y otras de referencia y diagnóstico. Consulta [descripción del producto](product-overview.md).

## ¿Selecciona automáticamente cables conformes a normativa?

La fuente revisada no acredita el dimensionamiento integral según códigos eléctricos. Ofrece una [referencia de conductores](conductors.md) y [estimaciones de caída de tensión](voltage-drop.md).

## ¿Puedo reutilizar valores entre cálculos?

Los módulos relacionados comparten contexto; sus proveedores de cálculo determinan cómo se propagan las modificaciones. Revisa los valores al cambiar de módulo. Consulta [arquitectura](architecture.md).

## ¿Puedo guardar y reanudar el trabajo?

La fuente implementa persistencia local y herramientas condicionadas de archivos de proyecto JSON. Consulta [proyectos y acceso](projects-and-access.md).

## ¿La aplicación admite español?

Contiene recursos de localización en inglés y español. El wiki tiene su propia configuración de idioma, independiente de la aplicación.

## ¿Son gratuitas todas las herramientas?

Algunas pantallas y modos tienen condiciones de acceso. El [modelo de acceso](projects-and-access.md#access-model) explica la distinción; consulta **Upgrade to PRO (Actualizar a PRO)** en la aplicación para conocer las ofertas disponibles.

## ¿Están certificados los resultados?

No. Consulta [responsabilidades profesionales](trust-and-responsibilities.md).

## ¿Qué datos necesito para calcular la caída de tensión?

Comprueba tensión, corriente, longitud de ida, resistencia, reactancia y contexto CA/CC o de fases. Para CA, revisa la hipótesis de factor de potencia. Consulta [caída de tensión](voltage-drop.md).

## ¿La estimación simplificada de cortocircuito es un estudio de falla en cualquier punto de la instalación?

No. Estima la corriente de falla en los terminales de la fuente utilizando sus parámetros en el modelo. Un estudio completo de la instalación requiere impedancias adicionales y otras contribuciones aplicables. Consulta [cortocircuito](short-circuit.md).
