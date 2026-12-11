# Dental chart and clinical history

The odontogram is an interactive dental chart connected to a patient's encounter. Clinicians document tooth-level and surface-level findings and consult chart history.

## Charting model

- Permanent, primary and mixed dentition support different stages of dental development.
- FDI and Universal notation are available, with conversion between systems.
- Tooth and surface interactions support structured findings.
- Specialty records contribute relevant implant and endodontic information.
- Prosthetic and orthodontic documentation can be represented in the appropriate charting context.

The clinician chooses the findings and confirms the information to be saved.

## Starting a new encounter

An encounter’s own chart takes precedence: when it exists, the application loads it. Otherwise, available prior patient chart information can provide a starting point for the new clinical record. Retrieving that information does not overwrite the earlier encounter.

Implant and endodontic records associated with the current encounter contribute to the chart presentation. The historical view preserves the selected record rather than substituting a later clinical state.

## Online interaction

Version 1.0.3 consolidates improvements to chart loading and navigation. Dental graphics are reused across applicable teeth, independent clinical reads can proceed together, and clinical defaults are retrieved when required. These changes reduce redundant work while retaining fresh information when a chart is opened.

See [clinical care](clinical-care.md), [architecture](architecture.md) and [engineering quality and evolution](quality-and-evolution.md).

## Example: compare two visits without replacing the first

Imagine two fictional encounters for the same patient. At the first visit, the clinician records a tooth-level finding and completes the encounter. At the next visit, a chart of its own takes precedence; if none exists, prior chart information can provide a starting point. The clinician reviews the findings for today and records any changes in the new encounter. A proposed treatment is a separate decision, not automatically a finding. FDI and Universal labels refer to the same tooth identity; reviewing an earlier record should preserve its recorded context. See [documents and history](documents-and-history.md).

The example explains record continuity, not diagnosis or treatment recommendations.
