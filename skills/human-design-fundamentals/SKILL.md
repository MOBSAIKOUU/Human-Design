---
name: human-design-fundamentals
description: Use when a task changes visible React UI, layout, responsive CSS, Tailwind classes, keyboard behavior, forms, or other web app interactions. Skip backend-only changes, internal refactors with no UI effect and non-UI work.
---

# Human-Design Fundamentals

Keep the user's task intact. Improve the smallest surface that solves it. If the director has already established the brief, apply these checks once.

## Choose scope

| Request | Response |
| --- | --- |
| Local change | Read the component, styles, states and affected callers. Implement directly. |
| Page within a product | Inspect an analogous screen and current project decisions. Reuse layout, tokens and interactions. |
| New identity, product or major navigation change | On implicit activation, surface the consequential design decision and offer the full $human-design workflow. Follow any direction already selected. |
| Critique or research only | Deliver findings without changing the app or design memory. |

Read existing design docs or `.human-design/DESIGN.md` when relevant. If a documented token is gone, use a verified live equivalent and flag the discrepancy. Resolve conflicts before changing shared rules. Don't reopen settled decisions.

Use [the topic guide](references/knowledge.md) for the relevant design question and [delivery checks](references/checks.md) for implementation and verification. Respect the project’s styling system. Keep small edits small.

## Local initiative

Fix adjacent defects in the same change when local, reversible and consistent with existing conventions. Inspect alternate focus treatments. When an outline reset leaves a touched field with no visible focus, include a local focus-visible repair. If the only supplied styles show a reset, include a scoped fallback and state the assumption. Honor any explicit restriction against extra edits.

Example — compact an inventory query using its live spacing token. Preserve the shared input and add a local ring if needed.

```css
.inventory .query { padding: var(--space-2); }
.inventory .query:focus-visible { outline: 2px solid currentColor; outline-offset: 2px; }
```

Check the ring against its actual background. A global reset, palette replacement, navigation restructure or change to data, permissions or business logic requires a scope check. Seek approval for changes beyond agreed bounds.

**Common mistakes** include treating a small diff as a small impact, deferring a safe local fix, and reporting compilation as visual verification. Report the requested change, extra fixes, actual checks and open issues separately. Avoid new documentation for a routine tweak.
