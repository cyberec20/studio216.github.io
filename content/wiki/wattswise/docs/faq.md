# Frequently asked questions about WattsWise

## Where can I install WattsWise?

Use the [WattsWise listing on Google Play](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) to install the Android application, or the [official product page](https://studios216.com/wattswise/) to learn about its features.

## What is WattsWise?

An Android electrical calculation application with connected power, voltage drop and other reference and diagnostic tools. See [product overview](product-overview.md).

## Does it automatically select compliant cables?

Comprehensive code-based cable sizing is not established by the reviewed source. It offers a [conductor reference](conductors.md) and [voltage-drop estimates](voltage-drop.md).

## Can I reuse values across calculations?

Related modules share context; their calculation providers determine how edits propagate. Recheck the values when switching modules. See [architecture](architecture.md).

## Can I save and resume work?

The source implements local persistence and conditional JSON project-file tools. See [projects and access](projects-and-access.md).

## Does the app support Spanish?

It contains English and Spanish localization resources. The wiki has its own language configuration, separate from the application.

## Are all tools free?

Some screens and modes have access conditions. The [access model](projects-and-access.md#access-model) explains the distinction; check **Upgrade to PRO** in the application for available offers.

## Are the results certified?

No. See [professional responsibilities](trust-and-responsibilities.md).

## Which voltage drop inputs do I need?

Check voltage, current, one-way length, resistance, reactance and AC/DC or phase context. For AC, check the power factor assumption. See [voltage drop](voltage-drop.md).

## Is the simplified short-circuit estimate a fault study at any point of an installation?

No. It estimates source-terminal fault current using the source parameters in the model. A full installation study needs additional impedances and other applicable contributions. See [short circuit](short-circuit.md).
