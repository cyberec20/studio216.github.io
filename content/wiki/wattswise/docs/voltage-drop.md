# AC and DC voltage drop calculations

WattsWise estimates conductor voltage loss from current, one-way length, resistance, reactance, supply voltage and phase context. Manual impedance inputs and a conditional standard-conductor mode are distinct ways to provide model data.

| Input | Meaning |
| --- | --- |
| Voltage and current | Shared electrical context |
| Distance | One-way length in metres |
| R and X | Resistance and reactance in ohms per kilometre |
| Power factor and phase system | AC relationship or DC mode |

## Calculation model

The provider converts ohms/km to the engine's ohms per thousand feet; length is converted from metres consistently. AC combines resistance times power factor and reactance times the sine of the power-factor angle, multiplied by two for single phase or the square root of three for balanced three phase. DC uses the resistive round-trip term. The screen reports voltage loss and its percentage.

For 230 V, 10 A, 20 m, unity power factor and R = 5 ohms/km, independent arithmetic gives 2 V or about 0.87%. Standard-conductor mode uses the internal copper reference and adjusts reactance for 50 versus 60 Hz.

Actual material, temperature and installation conditions can differ. Voltage drop does not determine ampacity, protection or compliance. See [conductors](conductors.md) and [presets and units](presets-and-units.md).
