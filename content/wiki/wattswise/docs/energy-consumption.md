# Energy consumption and cost calculator

The energy tool estimates the total energy of multiple equipment entries. It multiplies quantity, power in kW and operating hours for each positive entry, sums the results and applies a common tariff per kWh.

| Input | Meaning |
| --- | --- |
| Quantity | Number of equivalent units |
| Power (kW) | Assumed demand per unit |
| Hours | Duration for the selected period |
| Tariff | Cost per kWh in the user's currency context |

Two 1.5 kW loads running four hours and one 0.5 kW load running two hours total 13 kWh. At a tariff of 0.15 per kWh, the estimate is 1.95 currency units.

The tool does not model every tariff structure or replace metering. Demand charges, variable rates, duty cycles and taxes may need separate treatment. The module is access-controlled. See [projects and access](projects-and-access.md).
