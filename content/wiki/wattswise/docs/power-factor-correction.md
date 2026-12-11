# Power factor correction and capacitor estimates

The correction module represents an initial and a corrected power triangle. Supported input combinations derive apparent and reactive power from active power, power factor or other triangle quantities.

| Quantity | Role |
| --- | --- |
| Active power | Reference electrical power between operating points |
| Initial and target power factor | Define the two triangles |
| Initial and corrected reactive power | Their difference estimates the required reactive compensation |
| Frequency and voltage | Inputs for optional capacitance estimates |
| Connection | Single phase, three-phase star or delta in the calculation model |

For a synthetic 10 kW load, power factor 0.8 gives 7.5 kVAR; power factor 0.95 gives about 3.29 kVAR. The difference is approximately 4.21 kVAR. This is independent triangle arithmetic, not a capacitor-bank specification.

The screen is access-controlled. Equipment ratings, switching, harmonics and protective requirements need separate assessment. See [power and current](power-and-current.md) and [projects and access](projects-and-access.md).
