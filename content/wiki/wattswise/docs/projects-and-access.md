# Local persistence, project files and access

The reference implementation stores a local calculation session using Hive, allowing the previous technical context to be retained.

## Project exchange

In the application drawer, **PRO Tools** contains **Save Project** and **Load Project File**. Saving serializes shared state into a JSON file and opens the native sharing menu; loading uses the device file picker. Loading replaces the shared calculation state. This is not automatic cloud synchronization or a managed multi-user repository.

## Access model

The source separates basic calculations from conditional features through PRO status and temporary rewarded access. Power and Short Circuit do not contain the advanced-screen gate found elsewhere. Manual Voltage Drop and simple imbalance have different access boundaries from advanced modes. Conductor Reference, Conduit Fill, Energy Consumption, Insulation Diagnostics and Power Factor Correction have screen-level access controls. Project exchange is presented as a PRO tool.

To view available offers, use **Upgrade to PRO** or **Manage subscription** in the installed application. The [official WattsWise product page](https://studios216.com/wattswise/) describes the product, and the [Google Play listing](https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise) is the direct installation destination. Offers, eligibility and ad availability can vary. Live purchases, restorations and ads were not part of the controlled verification. See [commercial design](../decisions/commercial-design-decisions.md).
