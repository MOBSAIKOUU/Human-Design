# Design decisions by task

Use the row that addresses a real decision. These are design heuristics to test in context. Standards have their own definitions and exceptions.

## Visual foundations

| Question | Try | Where it breaks | Check |
| --- | --- | --- | --- |
| What should someone see first? | Give the primary action or information distinct type, position or whitespace. | Multiple loud actions compete. A monitoring screen may need the exception first. | Squint at the view and name the first two things you notice. |
| Which items belong together? | Use Gestalt proximity, alignment, repetition and enclosure to show group boundaries. | Equal gutters and nested cards flatten hierarchy. | Remove outlines in a preview and identify which label owns each value. |
| Can readers scan and compare? | Tune measure, weight, rhythm, size and leading with real content. Align numeric precision with tabular figures where supported. | Display type in tables hides differences. | Try narrow widths, long identifiers, currency and large text. |
| What should color and images convey? | Use semantic foreground and surface pairs. Let imagery identify real objects. | Color-only statuses and ornamental icons hide meaning. | Read in grayscale, both themes and with an image missing. |
| How expressive should layout be? | Borrow a movement's organizing principle for a specific purpose. | Asymmetry that scrambles reading order slows repetitive tasks. | Compare the first action and reading order on wide and narrow layouts. |

## Product decisions

| Context | Try | Counterexample | Check |
| --- | --- | --- | --- |
| Unfamiliar workflow | Ask for recent examples of the job, reuse users' terms and label inferred needs as hypotheses. | Fictional personas presented as research. | Can a representative user explain what happens next? |
| Many choices | Group by intent, expose frequent actions and disclose advanced options on demand. | Hiding every action in menus burdens expert work. | Count steps and decisions in the common path, including return navigation. |
| Errors and trust | State the problem and recovery near the control. Keep valid inputs. Explain consequential choices before commitment. | False urgency, preselected consent, logging private fields or obscure cancellation. | Try declining, correcting a mistake and retrying without losing work. |
| Feedback | Make progress, success and undo visible for long or reversible actions. | A transient toast is the only record of a failed payment. | Simulate delay, failure, repeated activation and reconnect. |

Consult [usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) for critique and [GOV.UK error summaries](https://design-system.service.gov.uk/components/error-summary/) for form recovery.

## Web interaction

| Context | Try | Counterexample | Check |
| --- | --- | --- | --- |
| Forms and dialogs | Persistent labels, input hints, field errors, focus transfer and return. | Placeholder as label, focus lost after closing. | Tab, Shift+Tab, Escape, Enter and failed validation. |
| Tables and filters | Native table semantics, units, visible applied filters, clear reset, explicit selection scope. | A custom grid for static data adds keyboard complexity. | Sort, filter to zero, clear, paginate, reload and check selection behavior. |
| Dashboards | Pick the decision first. Compare categories with bars, trends over time with lines. Provide textual values and units. | An unlabeled chart in a lookup flow displaces search. | Find the outlier and its magnitude without relying on hue or hover. |
| Touch, shortcuts, motion | Pair shortcuts with visible actions. Preserve spatial context and honor reduced motion. | Hover-only actions, single-key handlers firing while typing, motion hiding delays. | Operate with touch and keyboard. Repeat with reduced motion. |
| Exceptional states | Distinguish first use, no matches, loading, offline, error and denied access. Reserve stable space. | “No records” during a permission failure risks misleading the user. | Simulate each applicable condition without exposing private data. |

## Inclusive delivery

Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for formal criteria and [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) for widget interaction models. A spot check cannot establish conformance.

- At AA, check normal text at 4.5 to 1 and large text at 3 to 1. Check applicable non-text control cues at 3 to 1. Measure actual foreground and background in each relevant state. Consider the criteria's exceptions.
- Inspect keyboard order, visible and unobscured focus, names, roles, values and announced errors. Prefer native semantics. Adding an ARIA role alone supplies no keyboard operation.
- Check text resizing at 200% and reflow at 320 CSS px for ordinary vertically scrolling content. A genuinely two-dimensional table may need local scrolling while its surrounding controls wrap.
- Check 24 by 24 CSS px target size or the applicable spacing and other exceptions. Increase the usable area for frequent touch work. Keep density when it improves scanning without losing operability.
- For performance, measure before optimizing. Reserve image space, avoid avoidable layout shifts, compare interaction delay with realistic data, and recheck keyboard reach after virtualization. See [Web Vitals](https://web.dev/articles/vitals).
