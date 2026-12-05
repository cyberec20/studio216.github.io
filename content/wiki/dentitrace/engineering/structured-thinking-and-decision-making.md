# Structured thinking and decision-making

Human-led engineering requires deciding what problem deserves intervention, evaluating alternatives and controlling the transition from analysis to implementation. The dated project records show several explicit forms of structured analysis, in addition to requirements and regression testing. This is a reconstruction of documented practice, not an assertion that the owner manually authored every analytical response.

## Reasoning before implementation

The March product and UX requirements defined the problem, clinical scope and interaction goals before implementation. The April migration plan separated reuse of the SaaS foundation from the new dental frontend. By June, the administrative and clinical authority design established boundaries that later feature work had to preserve.

The June 18 plan already recorded a complementary search approach combining dependency graphs, code search and direct file inspection, with fallback when retrieval failed. This predates the later tool combination; it does not establish that every current index was used at inception.

In August, the owner-directed reconciliation removed work that already existed rather than treating a plan as an instruction to rewrite it. The distinction between a desirable goal, an actual gap and an authorized change remained essential.

## Six Hats and Design Thinking

The August 14 review of demonstration and real clinical data explicitly separated facts, perception, risks, benefits, alternatives and final disposition using Six Hats. The Design Thinking review then examined the jobs of the clinic administrator and the recipient of a report: explore safely when real data is absent, or inspect actual operational evidence.

| Perspective | Recorded application |
| --- | --- |
| Facts | Identify the available real and fictional data and existing dashboard. |
| Perception | Avoid a demonstration being mistaken for actual clinic activity. |
| Risks | Avoid mixed aggregates and misleading exported documents. |
| Benefits | Enable safe learning without sacrificing trust. |
| Alternatives | Compare silent fallback, mixed views and explicit selection. |
| Disposition | Adopt distinct origins with an explicit, labeled fallback. |

A separate Design Thinking review of clinical history asked which information belongs to the patient, to today's encounter, or to the recorded past. It rejected a single surface that mixed profile, encounter and prescription responsibilities. See [C07 — structured thinking](case-studies.md#c07-structured-thinking-in-product-decision-making) and [D22 — longitudinal care](../decisions/clinical-design-decisions.md#d22-separate-longitudinal-care-from-encounter-evidence).

## Data visualization as a semantic contract

The August 15 DataViz review organized statistics around analytical questions before choosing a chart. Units, data origin, currency, meaningful color, legends and textual equivalents were part of the design. The objective was not visual novelty but interpretation that remains meaningful in both the application and a report. See [D24 — analytics meaning and origin](../decisions/product-vision-and-scope.md#d24-design-analytics-around-the-meaning-and-origin-of-data).

## Multiple analytical perspectives

The October review of a maintenance plan recorded a Council of product, architecture, security, QA and outside-reader perspectives. It challenged an earlier claim of readiness, identified that planned evidence was not equivalent to executed evidence, and retained the requirement for authorization before implementation. This was an AI-assisted analytical review, not an independent human certification panel. Sensitive technical findings are intentionally not reproduced here.

The October specialty-form decisions distinguish three layers of acceptance: an interactive design preview, the owner\u2019s inspection of implemented forms, and separate technical verification. On October 29 the owner explicitly retained descriptive orthodontic fields alongside numerical measures. The recorded visual acceptance did not by itself approve every technical or persistence check. This is a concrete example of human judgment governing an AI-assisted implementation, without making the design preview a substitute for working software.

The November prosthesis design records distinct Six Hats, Design Thinking and Council passes, with accepted conclusions propagated into requirements and tests. See [C11 — semantic odontogram design](case-studies.md#c11-semantic-odontogram-design).

## Causal analysis and proportionate action

Comparing the same failed check against a reference revision, separating test-fixture problems from application behavior, and narrowing an intervention to the verified need are complementary reasoning techniques. The October audit-scope decision and November regression investigation show these practices in different domains. See [C08 — differential regression](case-studies.md#c08-differential-regression-investigation) and [C09 — transactional integrity](case-studies.md#c09-transactional-integrity-and-controlled-audit-scope).

The owner retains authority over scope and acceptance. The agents contribute technical and structured analyses, and conclusions are checked against the actual implementation. A methodological label is not proof that a decision is correct; its value lies in the explicit alternatives, rationale, observable constraints and evidence that follow.
