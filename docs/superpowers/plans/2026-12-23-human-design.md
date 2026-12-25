# Human-Design Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Deliver a portable local Codex package for grounded UI decisions in new and existing React web apps.

**Architecture:** Ship two sibling skills. The automatic fundamentals skill owns routine changes and verification. The explicit director reuses it and selects research, direction, audit and delivery guides as needed. Supporting specialisms are modules in the package so that only two skills compete for discovery.

**Tech Stack:** Markdown, Codex YAML metadata, JSON profiles, Python 3 standard library for package checks. No application dependencies.

**Spec:** [Approved Human-Design design](../specs/2026-12-22-human-design-design.md)

## Global Constraints

- Use `human-design` for explicit invocation and `human-design-fundamentals` for ordinary visible frontend changes. Leave backend work alone.
- Respect the project's React and vanilla CSS or Tailwind conventions. Keep memory local in existing docs or `.human-design/DESIGN.md`.
- Research and audit requests stop at findings. Full work requires three distinct previews and selection before production edits. Allow at most three automatic refinement passes.
- Keep approvals scoped. Never fabricate measurements, browser checks or test results. Never collect personal preferences in the background.
- Work in this local folder (Git repository initialized after initial drafting; no remote configured). Use file inventories and test evidence as checkpoints.

## Review Focus

1. A CSS utility shared by unrelated pages makes a one-line fix risky. Keep the change local.
2. A screenshot at unknown zoom cannot prove CSS sizes or unseen responsive behavior.
3. Conflicting dated and live observations should retain both contexts.
4. A hybrid of two preview directions needs a revised preview when decisions clash.
5. A missing browser or a stale memory entry should never produce a false success report.

---

## Task 1 — Routine frontend work

**Files** — `skills/human-design-fundamentals/{SKILL.md,agents/openai.yaml,references/checks.md,references/knowledge.md}`, `tests/scenarios.md`, `tests/results.md`.

**Interface** — Given a visible task and the local conventions, return the scoped change, adjacent fixes, checks run and checks unavailable. The director uses this same contract after approval.

- [x] Record control responses from isolated prompts before writing the skill. Include a rushed input change with a shared utility, missing focus, stale memory and no browser, a new page in an existing app and a backend-only task.
- [x] Identify observed omissions. Write the selection metadata and concise fundamentals entry. Add a scope table, one concrete correction and links to the relevant checks.
- [x] Write task-indexed guidance for visual foundations, product UX, interactions, accessibility and delivery. Give each topic a use case, exception, practical test and source where applicable.
- [x] Repeat the control prompts with the skill. Check that shared styling survives, the local focus issue is addressed, unavailable checks are disclosed and backend work stays untouched. Exercise both styling approaches.
- [x] Run `python3 "$CREATOR/scripts/quick_validate.py" skills/human-design-fundamentals` in a PyYAML environment. Expect validation success. Record results before moving on.

## Task 2 — Explicit direction and research

**Files** — `skills/human-design/{SKILL.md,agents/openai.yaml,references/research.md,references/library.md,references/directions.md,references/review.md,assets/profile.json,assets/decision.md}`, `skills/human-design/references/profiles/{product,component,movement}.json`, `tests/{scenarios.md,results.md,check.py}`.

**Interface** — Accept a brief or one focused request. Return a profile, critique, preview selection or verified change. Each profile has a kind, title, sources and findings. Source IDs bind observations to a URL or supplied file, date, viewport, state, element, method and evidence. Findings carry an ID, property, classification, value, supporting IDs and rationale. Use null for unknown values.

- [x] Run control prompts for a blocked reference, screenshot-only handoff, conflicting observations, audit-only request and an urgent greenfield brief. Record what happened.
- [x] Write `tests/check.py` with tests for profile integrity. Reject an exact CSS measurement backed only by a screenshot, a missing source ID and a recommendation without evidence. Run `python3 tests/check.py` and confirm missing profiles fail.
- [x] Implement explicit routing, focused exits, research and evidence handling. Verify one public product, component and movement. Include reusable settings and demonstrate two adaptations of a single reference.
- [x] Implement the three-direction comparison, static fallback, approval boundary, revision loop, redesign baseline, project memory and collaboration with Superpowers. Specify how each route ends.
- [x] Replay the controls. Require different task strategies with equal data, a revised preview for conflicting choices, source-specific results, and no application edits during audit or before direction approval.
- [x] Run `python3 "$CREATOR/scripts/quick_validate.py" skills/human-design` and `python3 tests/check.py`. Expect both to pass. Record fixes and repeat failing cases.

## Task 3 — Installation and release checks

**Files** — `README.md`, `tests/check.py`, `tests/results.md`.

**Interface** — Install both skill folders together in a documented Codex skills location. Preserve existing installations and configuration. Ship only the skill folders as runtime content.

- [x] Add package checks for broken resource paths and missing sibling skills. Verify they reject a temporary incomplete copy.
- [x] Document installation, invocation, removal and an optional project instruction for unreliable automatic selection. Include smoke prompts for fresh sessions.
- [x] Exercise the documented install in an isolated directory. Run `python3 tests/check.py` on the package and the isolated copy. Expect all checks to pass in both.
- [x] Compare ordinary, explicit and unrelated prompts in a fresh context. Distinguish host discovery from a test that supplies a skill path. Record any unavailable host checks, results and unresolved limitations.
- [x] Review the complete package against the approved spec. Verify the release files contain no private captures, machine-specific paths or unrelated changes.
