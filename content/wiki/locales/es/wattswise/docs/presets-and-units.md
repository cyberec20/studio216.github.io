# Preajustes eléctricos, unidades e idioma

La aplicación ofrece preajustes regionales y por país, además de ajustes manuales, para reducir la configuración repetitiva. Los preajustes sugieren un contexto de cálculo; no constituyen un código eléctrico nacional completo.

| Contexto | Función |
| --- | --- |
| Tensión y fases | Variables eléctricas compartidas |
| Frecuencia | Contexto de CA, incluida reactancia y capacitancia |
| Notación AWG o métrica | Presentación de la referencia de conductores |
| Inglés o español | Idioma de la aplicación |

Las variables de potencia utilizan kW, kVAR y kVA; la tensión y corriente utilizan V y A. R y X del conductor se expresan en ohmios/km y la longitud de caída de tensión en metros. Revisa las unidades mostradas antes de trasladar valores.

Los recursos de localización de Flutter admiten ambos idiomas de la aplicación. El wiki tiene su propia configuración de idioma, independiente de la aplicación. Elegir un preajuste no acredita conformidad normativa. Consulta [conductores](conductors.md) y [proyectos y acceso](projects-and-access.md).

## Ejemplo: cambia la frecuencia, no la norma de cumplimiento

Si un cálculo pasa de un contexto de 60 Hz a 50 Hz, inspecciona las entradas pertinentes de reactancia o capacitancia y los valores resultantes. Un ajuste preestablecido puede ayudar a establecer estas entradas, pero no selecciona las normas de instalación aplicables ni certifica el resultado.
