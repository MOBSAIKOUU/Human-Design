# Audit and verification

Start with the user's goal. Capture the actual starting state, trigger, outcome and recovery using safe data. If only a description is supplied, label findings as reported. Separate observed failures from design hypotheses. A read-only audit stops at the report.

Use [topic guidance](../../human-design-fundamentals/references/knowledge.md) and [delivery checks](../../human-design-fundamentals/references/checks.md) selectively. Compare the same data, viewport and task before and after a redesign. Inspect keyboard behavior and the interface at real sizes. Preserve business rules and permissions.

## Evaluate generic design by consequence

| Symptom | Decision test | Candidate correction |
| --- | --- | --- |
| Welcome panel, stats and chart above a work queue | How far must a repeat user travel to act? | Lead with the queue if the metrics do not guide the decision. |
| Card inside card, borders and shadows | Can the eye identify the correct grouping without the extra layer? | Use spacing or a divider. Keep boundaries around independently actionable objects. |
| Icons and gradient accents on every action | Is the next step still unmistakable? | Reserve emphasis for priority and keep meaningful status cues. |
| Three directions share one skeleton | Does a different person or task actually benefit? | Change information order and interaction model, then compare again. |
| Identical copy or composition across products | Would the text and structure still work with any company name? | Use product-specific verbs, real constraints and original composition. |

Report each finding as severity, affected task and state, evidence, impact, smallest correction and retest. Prioritize blocked tasks, data loss and inaccessible actions over friction and polish. Avoid numerical design scores unsupported by evidence.

For implementation, repair local issues, repeat affected checks up to three passes and stop when clear. Escalate structural changes outside scope. End with what changed, additional fixes, tests actually run, unresolved defects, unavailable checks and any remaining decision. For audit-only work, skip edits and memory writes.
