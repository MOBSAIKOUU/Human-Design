# From brief to selection

## Frame the decision

Identify one user, one consequential action, the constraints and what success looks like. Use actual vocabulary and representative non-sensitive sample data. For a redesign inspect current screens first. Record the action sequence, keyboard shortcuts, user state, URL behavior and relevant capture. Name what must survive. Distinguish a local refinement from a structural change.

Use [reference research](research.md) for choices that need evidence. If a reference can't be inspected, label the gap. Explore unfamiliar movements when useful. Start at distinctive unless the developer requests conventional, refined, expressive or experimental work. Adjust composition, density and motion within legibility and interaction constraints.

## Build a useful comparison

Use the same data, task, starting state and success criteria. Create three isolated, navigable previews with local sample state. A single browser document with three named views and a reset control works well. Use a project preview tool or temporary local HTML. Keep each option reachable, support keyboard use and avoid network writes, real credentials or production changes.

For example, a dispatcher must move repair 417 from Tuesday to Thursday and resolve a technician conflict.

| Direction | Primary interaction | Cost to check |
| --- | --- | --- |
| Schedule first | Pick the job on a resource calendar and select a free slot. Offer a keyboard alternative. | Crowding on phones |
| Exceptions first | Select the conflict from a queue and accept a suggested available time. | Less surrounding context |
| Job first | Open the work order and compare available technicians in its detail panel. | Slower batch work |

Make the outcome observable in every option. Test one failure and recovery. Present the preview link and a compact annotation for each option covering the following.

- The task strategy, visible difference and trade-off, including a situation where another option wins.
- Source links, relevant permitted captures, borrowed principle, purposeful departures and evidence limits.
- Type, hierarchy, color, spacing, density, navigation, states, narrow layout and motion. Distinguish proposed values from measured properties.

If interaction is unavailable, show three labeled static layouts or text wireframes with the same data. Identify untested behavior. Never claim the user saw a preview. If interactive previews were explicitly required, keep that requirement open.

Ask which direction or combination to continue with. Stop. When choices conflict, explain the conflict and show the reconciled preview for selection. A request to explore ends with the comparison. Approval of a preview by itself does not expand an exploration into production work.

## After approval

For authorized implementation, use [fundamentals](../../human-design-fundamentals/SKILL.md) once. Resolve the styling choice before new project setup if unspecified. Preserve existing architecture and task paths. Use [review](review.md) against the approved comparison.

Prefer existing project documentation. Otherwise use [the decision template](../assets/decision.md) in `.human-design/DESIGN.md` for durable approved choices. Link to live code. Flag stale entries, reconcile with the developer before changing shared behavior and avoid logging transient edits. Store project decisions locally. Never infer global taste from one choice.
