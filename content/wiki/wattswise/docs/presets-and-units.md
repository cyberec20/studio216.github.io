# Electrical presets, units and localization

The app provides regional and country presets and manual overrides to reduce repeated setup. Presets are suggested calculation context, not a complete national electrical code.

| Context | Role |
| --- | --- |
| Voltage and phases | Shared electrical variables |
| Frequency | AC context including reactance and capacitance |
| AWG or metric notation | Conductor reference presentation |
| English or Spanish | Application language |

Power variables use kW, kVAR and kVA; voltage and current use V and A. Conductor R and X use ohms/km and voltage-drop length uses metres. Inspect the displayed units before transferring values.

Flutter localization resources support both application languages. The wiki has its own language configuration, separate from the application. Selecting a preset does not establish code conformity. See [conductors](conductors.md) and [projects and access](projects-and-access.md).

## Example: change frequency, not the standard of compliance

If a calculation changes from a 60 Hz context to 50 Hz, inspect the relevant reactance or capacitance inputs and the resulting values. A preset can help establish these inputs, but it does not choose the applicable installation rules or certify a result.
