# Simplified short-circuit current calculator

WattsWise estimates source-terminal fault current using apparent power, voltage, phase system and percentage impedance. The model supports forward and reverse relationships between rated current and fault current.

## Model and example

For a single-phase source, rated current is kVA times 1,000 divided by voltage. For a balanced three-phase source, the divisor is the square root of three times the line-to-line voltage. In either case, fault current is rated current multiplied by 100 and divided by percentage impedance.

For an idealized balanced three-phase source of 100 kVA, 400 V and 5% impedance, arithmetic gives about 144.34 A rated current and 2.89 kA fault current. This is a simplified formula example, not an installation fault study.

Voltage and apparent power are shared with the other electrical tools. The historical correction preserved the exact apparent-power anchor when voltage changed. The model is not a full network analysis: upstream and conductor impedance, fault type, motor contribution and protection may change the result. See [calculation consistency case](../engineering/case-studies.md#c03-preserving-electrical-context-across-modules).

## Where does the estimate apply?

The simplified source-terminal estimate is not a calculation of fault current at an arbitrary downstream load. For example, a feeder's impedance may alter the available fault current at its far end. That requires additional analysis beyond this model. Do not use the example to select protective equipment without the appropriate engineering checks.
