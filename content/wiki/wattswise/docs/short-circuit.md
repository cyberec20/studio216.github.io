# Simplified short-circuit current calculator

WattsWise estimates source-terminal fault current using apparent power, voltage, phase system and percentage impedance. The model supports forward and reverse relationships between rated current and fault current.

## Model and example

Rated current is kVA times 1,000 divided by voltage, with the three-phase multiplier where applicable. Fault current is rated current multiplied by 100 divided by percentage impedance.

For an idealized balanced three-phase source of 100 kVA, 400 V and 5% impedance, arithmetic gives about 144.34 A rated current and 2.89 kA fault current. This is a simplified formula example, not an installation fault study.

Voltage and apparent power are shared with the other electrical tools. The historical correction preserved the exact apparent-power anchor when voltage changed. The model is not a full network analysis: upstream and conductor impedance, fault type, motor contribution and protection may change the result. See [calculation consistency case](../engineering/case-studies.md#c03-preserving-electrical-context-across-modules).
