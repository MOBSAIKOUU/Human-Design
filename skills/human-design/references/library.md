# Reference shelf

Use these dated profiles as starting evidence. Dates are inspection dates. Pages, code and documentation can change independently. Recheck claims that affect the design. These profiles include no runtime CSS measurements.

| Need | Profile | Limit |
| --- | --- | --- |
| Scope a result set | [GitHub Issues](profiles/product.json) · [public page](https://github.com/react/react/issues) | Exposed controls, without a live interaction test |
| Group errors and support correction | [GOV.UK error summary](profiles/component.json) · [component](https://design-system.service.gov.uk/components/error-summary/) · [Sass](https://raw.githubusercontent.com/alphagov/govuk-frontend/main/packages/govuk-frontend/src/govuk/components/error-summary/_mixin.scss) · [scale](https://design-system.service.gov.uk/styles/spacing/) | Source declarations and examples, subject to overrides |
| Separate task and context | [New Typography](profiles/movement.json) · [MoMA exhibition](https://www.moma.org/calendar/exhibitions/1013) | Historical composition principle. The web layout is a proposal. |

## One reference, two tasks

Both adaptations use the GOV.UK component's links to specific errors and a larger separation between groups. The following settings are recommendations.

| | Applicant correcting a long form | Operator repairing an import |
| --- | --- | --- |
| Goal | Find the next invalid field without losing other answers | Fix several rows before committing a batch |
| Grouping | Summary before the form, 1rem inset and 2rem separation from the form | Compact list by row in a side panel, 0.5rem between errors and 1rem between row groups |
| Behavior | Focus the summary on failed submission. Each link moves to the invalid input. | Selecting a row error reveals that row and focuses its editable cell. Retain other edits. |
| Narrow width | Wrap links and keep focus clear of the header. | Stack the list above the table and offer return to remaining errors. |
| Counterexample | One immediately visible field may need only local feedback. | Expanding all rows at once may bury the cell being corrected. |
| Check | Can someone fix a partial date by keyboard and resubmit? | Can someone fix two different rows, undo one and find the remaining error? |

To add a profile, follow [research guidance](research.md), preserve the evidence chain and obtain separate permission before sharing material across projects.
