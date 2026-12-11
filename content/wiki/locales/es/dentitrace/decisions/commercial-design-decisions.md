# Decisiones de diseño comercial

## D15 — Diseñar para el cambio de proveedor de pagos

**Origen del diseño.** El diseño comercial inicial exigió comportamiento de negocio común entre proveedores de pagos. La transición del 17–23 de noviembre de 2026 evaluó el cambio de Lemon Squeezy a Paddle Billing.

**Contexto.** Las reglas comerciales deben conservar su significado cuando la empresa cambia de proveedor de pagos.

**Alternativas y decisión.** La especificación inicial de pagos eligió explícitamente un diseño de adaptadores de proveedor alrededor del comportamiento comercial común. El trabajo posterior introdujo Paddle Billing preservando la relación histórica pertinente con Lemon Squeezy.

**Fundamento.** Una acción comercial no equivale a la interfaz de un proveedor concreto ni a una confirmación de navegador. La aplicación necesita conceptos consistentes de compra verificada, período pagado, cancelación, reembolso y acceso.

**Compromiso.** Una capa comercial común no elimina la semántica específica de cada proveedor. La transición exigió comparar comportamiento real de proveedor, transacciones históricas e interfaz correspondiente.

**Verificación y resultado.** Una campaña automatizada del 23 de noviembre registra 945 casos backend, 196 frontend y tres comprobaciones PostgreSQL aisladas satisfactorios. El historial de versiones también registra recorridos Paddle Sandbox. Son tipos distintos de evidencia, no una afirmación de que se repitieran todos los posibles recorridos Live de renovación o reembolso. Se verificó disponibilidad del checkout de producción al lanzamiento.

**Lectura relacionada.** [Flujo de suscripción publicado](../docs/clinic-and-account.md#subscription-and-trial); [C05 — Transición de proveedor de pagos: preservar significado de negocio](../engineering/case-studies.md#c05-payment-provider-transition-preserve-business-meaning).

## D14 — Separar acceso de clínica de membresía personal y pagos de pacientes

**Origen del diseño.** Los requisitos dentales y comerciales iniciales separaron membresía, acceso de clínica, invitaciones de personal, referidos y pagos por tratamiento. Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) confirman suscripciones y registros por clínica.

Un profesional puede pertenecer a varias clínicas con responsabilidades diferentes. Una clínica también registra dinero recibido por atención y compra acceso al software.

**Decisión.** Mantener membresías de clínica y acceso comercial distintos para cada espacio de trabajo. Los pagos de pacientes permanecen asociados a planes de tratamiento; no constituyen la suscripción de software. Las invitaciones de equipo y referidos de adquisición cumplen propósitos diferentes.

**Fundamento.** Membresía, autoridad clínica, saldos de pacientes y acceso pagado al software responden preguntas de negocio distintas. Su separación evita interpretación ambigua.

**Evolución y compromiso.** Los requisitos iniciales consideraron cobro por puestos, almacenamiento o acceso a funciones. El producto publicado utiliza acceso y permisos por clínica. Los registros revisados no establecen una comparación contemporánea completa entre modelos alternativos de precios, por lo que no se atribuye retrospectivamente al propietario el fundamento comercial de cada cambio.

**Verificación y resultado.** Las [preguntas frecuentes oficiales](https://dentitrace.studios216.com/faq) describen suscripciones, registros y cuotas independientes por clínica. El espacio financiero publicado registra por separado pagos de tratamientos.

**Lectura relacionada.** [Espacio de clínica](../docs/product-overview.md#users-and-clinic-workspace); [Pagos de pacientes frente a suscripciones](../docs/clinical-finances.md#distinct-financial-contexts).

## D16 — Preservar el significado de un período pagado

**Origen del diseño.** Los requisitos comerciales iniciales establecieron conceptos distintos de prueba, pago, cancelación y reembolso. La transición de noviembre y las preguntas frecuentes de precios de diciembre aclaran las reglas publicadas de períodos pagados y renovación.

Los requisitos originales de pagos describen prueba, planes pagados, cancelación, reanudación y reembolso, pero contienen propuestas comerciales anteriores. Los registros de versiones posteriores establecen la política implementada.

**Decisión.** Activar acceso de pago tras verificar el pago; distinguir detener futuras renovaciones de perder inmediatamente un período pagado; distinguir cancelación de reembolso. La política actual de cambios de plan recurrente conserva el acceso durante el período pagado aplicable antes de comprar otro plan recurrente.

**Fundamento.** El cliente no debería perder derechos ya pagados únicamente por cambiar una preferencia de renovación. Un estado comercial visible debe reflejar el resultado verificado, no solo el inicio de una solicitud.

**Compromiso.** Una semántica clara de ciclo de vida exige transiciones de estado y conciliación cuidadosas. Simplificar la interfaz no debe ocultar la diferencia entre resultados pendientes y confirmados.

**Verificación y resultado.** Las [preguntas frecuentes de precios oficiales](https://dentitrace.studios216.com/pricing) describen prueba gratuita sin cobro automático, comportamiento actual de planes recurrentes y acciones elegibles de reembolso. Los registros de transición proporcionan evidencia automatizada focalizada y de Sandbox, con excepciones explícitas para escenarios no ejecutados.

**Lectura relacionada.** [Suscripción y prueba](../docs/clinic-and-account.md#subscription-and-trial); [C05 — Transición de proveedor de pagos: preservar significado de negocio](../engineering/case-studies.md#c05-payment-provider-transition-preserve-business-meaning).

[Gestión de clínica y cuenta](../docs/clinic-and-account.md) · [Caso de estudio comercial](../engineering/case-studies.md)
