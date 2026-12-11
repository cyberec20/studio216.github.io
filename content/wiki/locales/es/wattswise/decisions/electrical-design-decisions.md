# Decisiones del modelo eléctrico y la interacción

## D08 — Separar desviación simple de corriente y análisis fasorial

**Contexto y elección.** El plan de desequilibrio distinguía diagnóstico aritmético y análisis vectorial. El motor implementa ambos, con acceso condicionado al modo avanzado.

**Compromiso y resultado.** Las magnitudes por sí solas no determinan la corriente de secuencia negativa. El cálculo avanzado requiere fasores significativos y un denominador de secuencia positiva válido. Consulta [desequilibrio trifásico](../docs/three-phase-imbalance.md).

## D07 — Distinguir referencias nominales de propiedades del conductor

**Contexto y elección.** Un usuario puede necesitar una referencia de conductor sin un estudio completo de dimensionamiento. La implementación utiliza un identificador y una tabla seleccionada con etiquetas nominales, área real, R y X separados, en lugar del modelo de conversión continua originalmente propuesto.

**Compromiso y resultado.** Una tabla finita favorece la reutilización, pero no representa todos los conductores. Consulta [conductores](../docs/conductors.md).

## D06 — Tratar la configuración regional como contexto editable

**Contexto y elección.** El plan maestro proponía fórmulas universales y sugerencias regionales en vez de un código impuesto. Los preajustes y ajustes manuales implementan esa intención.

**Compromiso y resultado.** Configurar más rápido no acredita conformidad normativa. Consulta [preajustes y unidades](../docs/presets-and-units.md).
