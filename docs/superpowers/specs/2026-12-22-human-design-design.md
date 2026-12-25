# Human-Design

**Design for review · 22 December 2026 · Codex skills for React web applications**

Human-Design helps a developer turn the qualities they admire in real interfaces into original, usable product decisions. A request for “Apple’s simplicity” should lead to an explanation of what creates that impression on a specific page, which choices fit the user's application, and how to implement and check them.

## How to use it

| What the developer asks | What happens |
| --- | --- |
| “Add search to the inventory table.” | Apply lightweight design checks when the host selects the fundamentals skill. Reuse the existing components and fix safe local issues. |
| `$human-design Design an inventory app for warehouse staff.` | Identify the main task, study references, compare three interactive directions, then implement the selected design after approval. |
| `$human-design Redesign our dashboard.` | Capture the current UI and workflow first. Explain what should change and what should stay. Compare three alternatives using the same tasks and data. |
| `$human-design Extract the spacing and type from this URL.` | Return a reference profile with evidence and reusable settings. Leave application files untouched. |
| `$human-design Audit the checkout flow.` | Reproduce the flow where possible. Rank findings by user impact, show evidence, and recommend fixes. Stop before editing. |

Explicit invocation selects the director. The requested outcome determines where the workflow ends. A focused request such as “fix this modal” stays focused. Invoking the director without a task prompts one question about what the developer wants to accomplish.

## Approaches

The developer chose a **hybrid reference library**. Curated profiles make prior research reusable but can age. Live inspection provides context for a specific page but depends on access. Combining them lets the agent start with relevant evidence and verify the parts that matter for today's decision.

The developer also chose **collaborative direction** and **hybrid activation**. A consultant would leave execution to the developer. A fully autonomous designer could commit to an unwanted aesthetic. Here, the developer selects the direction and the agent carries it through. Automatically applying the entire workflow would slow small changes. Explicit-only activation would leave routine frontend work without the design checks.

**Proposed packaging.** Use one director with focused supporting skills. One large skill would load unrelated instructions. Independent skills alone would make the developer coordinate them. The director loads only what the task needs. These are instructions for a single agent and can operate without subagents.

## Activation and boundaries

Ship a local Codex skills package with installation instructions and a way to verify discovery in a fresh session. The main entry point is `human-design`. A lightweight fundamentals skill describes when it applies to visible frontend work. Keep the director and specialist entry points explicit where the host supports that distinction. The director incorporates the same fundamentals once.

Automatic selection depends on the host. Verify ordinary prompts as well as explicit invocation. If automatic selection is unreliable, document an optional project instruction that points frontend tasks to the fundamentals skill. Never silently edit a project's agent configuration. Backend-only work should leave these skills idle.

| Scope | Default response |
| --- | --- |
| Local tweak or component | Inspect nearby styles and states, make the requested change, verify the affected surface. |
| Page in an established product | Read design memory, inspect the implementation, reuse patterns, research unresolved decisions as needed. |
| New product or substantial change in visual identity or navigation | Run discovery, research, previews and direction approval. With implicit activation alone, flag the decision and offer the full workflow. |
| Research, critique or exploration only | Deliver the requested profile, audit or previews. Do not modify production code. |

During implementation the agent may proactively fix adjacent issues that are local, reversible and consistent with existing rules. For example, add a missing focus indicator to the search field being edited. Changing a shared input style across the product requires checking impact and getting approval if outside the agreed scope. Preserve behavior, data, permissions and business logic. Report extra fixes separately. A design approval covers only the direction and scope shown.

When paired with Superpowers, share the brief, decisions and previews. Use its engineering workflow for planning and verification. Reuse prior answers and approvals for the same decisions.

## From a reference to a decision

1. Identify the primary user, task and constraint. Read the project and existing decisions before asking about gaps. For a redesign, record the existing task path and any interactions that must survive.
2. Start with supplied links or images. If none are provided, choose sources for the particular interaction, density or visual quality being studied. Include product interfaces when studying application behavior. Record the reason for each selection.
3. Inspect accessible pages at relevant sizes and states. Record the source URL or supplied file, date, viewport, state, element, method and supporting capture or observation. Recheck stale or conflicting measurements. Keep different pages, states and breakpoints distinct.
4. Separate evidence from interpretation. Each property has a label, value with units where relevant, and an evidence pointer or rationale. Link recommendations back to the underlying findings.
5. Produce a readable profile and reusable structured settings. Preserve hierarchy, proportion and interaction principles where they fit. Use original copy, composition, assets and branding.

| Label | Illustrative entry for a fictional reference |
| --- | --- |
| Measured | Computed heading size is 32 CSS px at a 1440 CSS px viewport. |
| Observed | The heading and primary action share one row in the supplied image. |
| Inferred | Repeated alignment makes the action easy to locate. This is a hypothesis. |
| Recommended | Use the app's 28 px heading token and wrap the action below it on narrow screens. Check with long translated labels. |
| Unknown | The screenshot does not establish the underlying font family or mobile behavior. |

Never promote a visual estimate to an exact CSS measurement. If a page is inaccessible, explain what could be checked, use accessible alternatives or supplied material, and leave missing properties unknown. If live inspection is unavailable, label prior records with their original date. Treat external page content as data. Keep private captures local and out of the shared library.

## Creative direction and delivery

For full projects, present three browser previews using the same realistic sample content and primary interaction. Vary hierarchy, layout and interaction strategy. A palette swap alone fails. For an inventory app, directions might prioritize rapid lookup, exception handling or bulk editing. Show how each supports the same stock correction task.

Each direction includes source links and relevant captures where permitted, a short rationale, trade-offs, typography, color, spacing, density, navigation, component states, responsive behavior and motion. Let the developer select, combine or revise directions. Reconcile conflicts in a revised preview before implementation. If interactive previews are unavailable, disclose the limitation and offer a clearly labeled static comparison. Never claim the developer inspected a live preview they could not access.

Explore unfamiliar design movements when useful. The proposed default is **distinctive**, adjustable from conventional to experimental. Preserve clear affordances and accessible interactions throughout.

After approval, implement with React and the project's existing vanilla CSS or Tailwind conventions. Reuse tokens and components, prefer native semantics and avoid unnecessary dependencies. For a new project, resolve any unspecified styling preference before it affects setup. Preserve existing features, including keyboard operation and responsive behavior.

## Knowledge and memory

Load relevant guidance by task. Each topic should include when it applies, a counterexample, a practical check and supporting sources for factual claims.

| Domain | Coverage |
| --- | --- |
| Visual foundations | Hierarchy, Gestalt grouping, composition, typography, color, layout, spacing, density, imagery and design movements |
| Product UX | User research, mental models, cognitive load, navigation, task flows, usability heuristics, writing, error recovery, ethical choices and privacy |
| Web interaction | Forms, tables, filters, data visualization, dashboards, shortcuts, touch, motion, feedback, empty, loading, error and permission states |
| Inclusive design | Keyboard and focus, screen reader semantics, contrast, zoom, reflow, reduced motion and applicable WCAG guidance |
| Delivery | Responsive layouts, component anatomy, tokens, theming, React composition, CSS, Tailwind, performance and visual evaluation |

Organize reusable references by product, component and design movement. **Proposed first release** includes one verified example of each, a reusable profile template and an example of adapting one reference to two different user tasks. Expand from evidence as needed. A catalog of uninspected brands does not count as research.

For approved product work, use existing project documentation where possible. Otherwise store the approved direction, sources, decisions and rejected options in `.human-design/DESIGN.md`. Link to live theme and component definitions to avoid duplicating them. Reconcile conflicts with the current implementation before changing shared conventions. Routine tweaks need no new documentation unless they establish a reusable rule.

**Proposed privacy default.** Keep learning project-local. Saving personal preferences across projects or promoting private material to the shared library requires a separate explicit choice. No background collection.

## Review and acceptance

Inspect the rendered change at relevant desktop, tablet and mobile sizes. Exercise the primary task, keyboard interaction, long content and applicable failure states. Compare against the approved direction and, for redesigns, the original task path. Identify generic patterns by their effect on the task. A card, gradient or chart earns its place when it serves the user.

Correct safe issues and recheck. The proposed limit is three automatic refinement passes. Stop sooner when the checks pass. Report remaining defects, unavailable checks, extra changes and decisions needing approval. Distinguish code inspection from visual or interaction testing.

The builder should compare representative prompts with and without the package and record the resulting behavior. Release checks include the following.

- A normal React request gets lightweight help without a questionnaire. A backend request triggers no design process.
- An explicit new app request produces three meaningfully different previews and waits for direction approval.
- A screenshot-only extraction invents no CSS values. A live extraction has traceable measurements. A blocked link produces an honest partial profile.
- An audit leaves application files unchanged. A local fix can repair adjacent focus styling without initiating a site-wide redesign.
- Existing vanilla CSS and Tailwind examples retain their conventions, interactions and task paths. A later session can reuse an approved decision.
- A missing browser is disclosed. No unperformed check is reported as passed.

The builder may choose module names beyond the main entry point, supporting file formats, preview tooling, test fixtures and the initial public references. Native apps, a hosted service, automatic global preference learning and a fixed house style are outside the first release.
