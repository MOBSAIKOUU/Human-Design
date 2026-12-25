---
name: human-design
description: Use when the developer invokes Human-Design for a web app, reference extraction, UI or UX critique, original design directions, or React implementation and redesign.
---

# Human-Design

Start with a user action. Convert evidence from real interfaces into design choices that support that action. The developer chooses the direction. Carry the selected direction through implementation and visual review.

## Route by the requested result

Read the project and previous decisions first. Reuse settled answers, including those from Superpowers. If invoked alone, ask one question about the task. Ask for missing information only when it would change a decision.

| Intent | Read on demand | Finish at |
| --- | --- | --- |
| Extract or study a reference | [Research](references/research.md) | Human-readable profile and reusable settings with source IDs, observations, recommendations and unknowns |
| Audit or critique | [Review](references/review.md) | Findings ranked by task impact and fixes to verify |
| Explore a direction | [Research](references/research.md) and [directions](references/directions.md) | Previews and the choice to make |
| Local change or page within an existing system | [Fundamentals](../human-design-fundamentals/SKILL.md) | Scoped change and checks |
| New product, major redesign or navigation change | [Directions](references/directions.md), [research](references/research.md), then [review](references/review.md) | First stop for direction selection. After approval, deliver, check and record the decision. |

Read-only outcomes leave project files and memory unchanged. Use temporary, isolated previews. Explicitly requested exports go to the requested location. For “audit and fix”, separate safe local repairs from changes needing a design decision.

## Decision rules

- Inspect supplied material first. Choose live references for the actual task and consult the [curated library](references/library.md) where relevant. Reuse principles and proportions with original content, composition and assets. Preserve source context for every claim.
- Even under time pressure, give three distinct task strategies for full design work. Use the same example data and goal across three interactive previews. If unavailable, label three static alternatives and explain the limitation. Stop for selection before production edits. A mix with incompatible choices needs a revised preview.
- Apply **human-design-fundamentals** once for implementation. Respect React and existing CSS or Tailwind. Check the rendered result, fix safe adjacent issues and record reusable decisions in project memory. If paired with Superpowers, share the approved brief and let its engineering workflow handle planning and tests.

## Common mistakes

| Warning sign | Corrective action |
| --- | --- |
| “The source must use 24px.” | Separate screenshot observation, exact CSS unknown and a proposed starting token. |
| “Build the first form now.” | Compare how the user finishes the task. Three reskins of the form fail this check. |
| “A two-line global fix is faster.” | Trace callers. Scope the repair or ask before changing shared behavior beyond the brief. |
| “The build passed, so the layout works.” | Report the build separately. List uninspected widths and interactions. |

Example — for a support inbox, compare an inline queue, a conversation with context pane, and a keyboard-driven triage sequence. Each must let the agent assign the same ticket, see the result and recover from failure.
