# Studios216 Visual Quality Lab — Web v0.4.0

Published educational self-assessment integrated with Studios216.

## Routes

- ES: `/es/herramientas/visualizacion-datos/`
- EN: `/tools/data-visualization/checklist/`
- Directory: `/tools/`

Both routes share the canonical engine in `/assets/visual-quality-lab/` and use the site's real logo, product links and navigation. The JS language toggle preserves responses; canonical and hreflang tags describe the initial language of each page.

## Functional scope

- 77 independently written evaluation criteria, eight persistent report dimensions, fourteen chart families, nine analytic tasks, two depths and medium/audience selection.
- Adaptive rubric: Essentials uses a soft target of 22, but retains every applicable critical criterion and dimension coverage; Full includes all relevant criteria. Dashboard questions reflect selected families and their subtypes; unknown/multiple variants conservatively include potentially applicable subtype checks. Assess all charts of a family using the worst known compliance or cannot assess. Six optional feature flags and live/standalone use govern relevant criteria.
- Five response choices: meets, partly, does not meet, N/A and cannot assess.
- Completion, unweighted observed compliance, assessed coverage, critical failures, partial critical deficiencies and unverified critical criteria remain separate. Score = points / maximum for scored answers (0, 1, 2). Coverage = scored criteria / (selected minus noncritical N/A). Critical N/A remains unverified and in coverage base. No scored items means no score; incomplete or unknown items remain pending. Diagnostic precedence: critical failure, partial critical deficiency, pending, no critical flag. This is not a certification.
- No account, backend, file upload, image recognition or automatically transmitted assessment answers.
- Markdown prompt for an external AI and enriched JSON share an assessment ID and timestamp. TXT preserves the complete plain-text handoff; PDF uses browser print of the report. Optional localStorage only on explicit Save.
- JSON lists all selected criteria; Markdown lists EVERY self-reported finding, pending unknown, N/A and met criterion.
- The bilingual three-part guide explains how to use ChatGPT, Claude, Gemini, or another external AI with MD, JSON and the learner-provided original file.
- This website provides no AI editing service or upload endpoint; the original file is given by the learner directly to their chosen AI.
- Related courses, author profile and educational articles are secondary to the assessment.

## Source and claims

Inspired at the concept level by Cole Nussbaumer Knaflic's *Storytelling with Data* and Dave McKinsey's *Strategic Storytelling*, expanded through source-grounded Dataviz methods (C03 data-driven storytelling, C04 evaluation visualization, C05 rendering integrity, C08 standalone reading, C10 area and Gantt). The sourceMechanisms IDs in rules.js are traceability for original editorial adaptations, not copied questions or author-endorsed scores. This is guided self-assessment, not an external technical certification.

## QA

`node scripts/qa_visual_quality_lab.mjs`

`node scripts/qa_visual_quality_handoff.mjs`

The Node tests assert 77 unique rules and expanded graph/task/medium/depth, subtype and dashboard combinations, pagination, scoring and critical gates. Additional Edge DevTools integration tested ES/EN, logo, five choices, saved answer across language switching, full report, JSON/TXT downloads, print-to-PDF, mobile overflow and absence of console errors, broken HTTP responses or external network requests on tested pages.

The source root remains a static site, with no framework or dependency installation. Avoid exposing students' response payloads to third-party analytics, including session recording, without a separate explicit privacy review.

## v0.4.0 export contract

- Frozen ID and timestamp shared across JSON, MD and TXT; switching languages retains them.
- New handoff schema 0.4.0 while rubric schema remains unchanged.
- No browser-to-AI network traffic, file uploads, or claiming to have inspected an original chart.
- Full ES/EN browser and programmatic regression, privacy boundary and public artifact validation required.

## v0.5.0 / rubric 0.4 compatibility
- New rubric schema studios216.visual-quality-lab.0.4 and handoff 0.5.0; new exports preserve former fields and add partial critical IDs, diagnostic, coverage base, eligible count and per-criterion source trace. Legacy handoff 0.4.0 remains readable by the Markdown builder. Never compare scores across rubric versions without reconciling criteria.
- Saved v0.3 drafts remain available, migrated on explicit Restore; only unchanged eligible answers are retained. New/revised criteria must be answered. The old storage is not overwritten automatically; explicit reset removes both keys.
- Critical N/A is not equivalent to a verified pass. The tool does not independently inspect charts, measure user comprehension, certify visual quality or upload any answers.
