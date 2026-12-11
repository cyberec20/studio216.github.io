# Electrical power and current calculator

The power screen relates voltage (V), current (A), active power (kW), reactive power (kVAR), apparent power (kVA) and power factor for single-phase and balanced three-phase calculations. The edited field determines which quantity is retained.

| Edited quantity | Reference implementation |
| --- | --- |
| Voltage | Preserve apparent power and recalculate current |
| Current | Reconstruct apparent, active and reactive power |
| Active power | Reconstruct the triangle and current using power factor |
| Reactive power | Derive active power and power factor from apparent power |
| Apparent power | Recalculate current and other powers |
| Power factor | Recalculate active and reactive power at the same apparent power |

## Model and illustrative example

Apparent power in kVA equals voltage times current divided by 1,000, with a square-root-of-three multiplier for balanced three phase. At unity efficiency, active power equals apparent power times power factor; reactive power follows the power triangle.

For a balanced three-phase circuit at 400 V line-to-line, 10 A and power factor 0.8 at unity efficiency, independent arithmetic gives 6.93 kVA, 5.54 kW and 4.16 kVAR. This illustrates the formula rather than an observed device result. Efficiency introduces additional interaction semantics and must not be assumed to apply uniformly across screens.

See [voltage drop](voltage-drop.md), [power factor correction](power-factor-correction.md), and the [bidirectional power triangle article](https://studios216.com/articles/en/bidirectional-power-triangle/).

## When a motor rating is not electrical input power

The mechanical output rating of a motor and its electrical input power are different when efficiency is below unity. Before entering kW, establish what the number represents and which input the current screen expects. For an illustration of the difference, read the [bidirectional power triangle article](https://studios216.com/articles/en/bidirectional-power-triangle/). Do not assume all screens interpret efficiency in the same way.
