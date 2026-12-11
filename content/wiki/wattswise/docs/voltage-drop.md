# AC and DC voltage drop calculations

WattsWise estimates conductor voltage loss from current, one-way length, resistance, reactance, supply voltage and phase context. Manual impedance inputs and a conditional standard-conductor mode are distinct ways to provide model data.

| Input | Meaning |
| --- | --- |
| Voltage and current | Shared electrical context |
| Distance | One-way length in metres |
| R and X | Resistance and reactance in ohms per kilometre |
| Power factor and phase system | AC relationship or DC mode |

## Calculation model

The provider converts ohms/km to the engine's ohms per thousand feet; length is converted from metres consistently. In AC, multiply current and one-way length by the impedance term: resistance times power factor plus reactance times the sine of the power-factor angle. Multiply the result by two for single phase or by the square root of three for balanced three phase, with consistent units. DC uses the resistive round-trip term. The screen reports voltage loss and its percentage.

For a single-phase AC circuit at 230 V, 10 A, 20 m one-way length, unity power factor and R = 5 ohms/km, independent arithmetic gives 2 V or about 0.87%. Standard-conductor mode uses the internal copper reference and adjusts reactance for 50 versus 60 Hz.

Actual material, temperature and installation conditions can differ. Voltage drop does not determine ampacity, protection or compliance. See [conductors](conductors.md) and [presets and units](presets-and-units.md).

## Worked example: balanced three-phase voltage drop

Assume a 400 V line-to-line supply, 20 A, 50 m one-way length, R = 2 ohms/km, X = 0.08 ohms/km and inductive power factor 0.8. The sine of the power-factor angle is 0.6.

| Step | Independent arithmetic |
| --- | --- |
| Convert length | 0.05 km |
| Impedance term | 2 × 0.8 + 0.08 × 0.6 = 1.648 ohms/km |
| Voltage drop | √3 × 20 × 0.05 × 1.648 ≈ 2.85 V |
| Percentage | 2.8544 / 400 × 100 ≈ 0.714% |

If current alone rises to 25 A, the same assumptions give approximately 3.57 V or 0.892%. Recheck the shared current and other inputs in the app. This is an independent formula illustration, not a measured installation, device result or compliance determination.
