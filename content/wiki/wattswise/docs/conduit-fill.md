# Conduit fill calculator

This tool compares the occupied cross-sectional area of cables with the internal cross-sectional area of a circular conduit. It accepts internal conduit diameter and cable entries with outside diameter and quantity.

## Model

1. Calculate circular conduit area.
2. Calculate each cable area and multiply by quantity.
3. Sum occupied area and divide by conduit area.
4. Express the ratio as a percentage and compare with the model's count-dependent limit.

The implemented limits are 53% for one cable, 31% for two and 40% for three or more. They are reference comparisons, not universal installation approval.

A synthetic 25 mm internal diameter with three 6 mm outside-diameter cables gives 17.28% fill. This is arithmetic, not a recommended installation. Actual cable and conduit dimensions, applicable rules and exceptions require independent assessment. Access is conditional; see [projects and access](projects-and-access.md).
