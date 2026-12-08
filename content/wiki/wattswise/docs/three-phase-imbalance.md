# Three-phase current imbalance and symmetrical components

WattsWise implements a magnitude-based current imbalance model and an advanced phasor-based model. The two descriptions are not interchangeable.

## Simple mode

The engine computes average current, maximum absolute deviation from that average and the deviation as a percentage. For 90 A, 100 A and 110 A, independent arithmetic gives an average of 100 A and a deviation of 10%.

## Advanced mode

The calculation adds a phase angle for each current, constructs complex phasors and applies a symmetrical-component transformation with a 120-degree operator. It returns positive-, negative- and zero-sequence magnitudes and the negative-to-positive ratio where the positive sequence is nonzero.

Indicative model categories do not establish equipment condition. Zero output does not establish balance if inputs or denominators are invalid. The advanced switch is entitlement-controlled. See [architecture](architecture.md) and [professional responsibilities](trust-and-responsibilities.md).
