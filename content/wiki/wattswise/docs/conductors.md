# AWG, kcmil and metric conductor reference

The conductor screen uses a curated reference rather than a general-purpose cable sizing engine. A conductor identifier associates AWG or kcmil labels, metric reference labels, actual nominal area, resistance and reactance.

## Nominal reference and physical area

The metric label is not necessarily the actual AWG cross-sectional area. For example, the internal reference associates 12 AWG (approximately 3.31 square millimetres) with a nominal 4 square millimetre metric label. This is a reference mapping, not proof of exact equivalence.

The reference uses copper resistance at its stated reference temperature and reactance at 60 Hz. Voltage Drop can retrieve those values and scale reactance for 50 Hz. Actual conductor construction and installation can differ.

The reconciled screen is access-controlled, contrary to the original proposal for an unrestricted conversion tool. No automatic code-based cable sizing or ampacity guarantee is established. See [voltage drop](voltage-drop.md) and [scope decisions](../decisions/product-vision-and-scope.md).
