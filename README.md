# Human-Design

Design React web apps with real references, compare alternatives and keep everyday CSS or Tailwind changes small. This package contains two local Codex skills.

| Request | Expected result |
| --- | --- |
| Add search to this inventory table. | Lightweight checks when Codex selects the fundamentals skill. |
| `$human-design Design a stock correction app for warehouse staff.` | Research and three interactive directions for one task. Choose before implementation. |
| `$human-design Extract the spacing from this screenshot.` | Observations, unknown settings and suggested tokens with evidence. |
| `$human-design Audit our checkout recovery flow.` | Findings and retest steps. No project edits. |
| `$human-design Redesign these filters using the existing CSS.` | Preserve the current task and styling conventions. Scope the work before changing shared behavior. |

## Install locally

Keep the two folders beside each other. From this package's root, set the destination to a project you control. The commands below install into the current project by default. Change the first line to target a different project. For a user installation choose `dest="$HOME/.agents/skills"` instead. Choose one location to avoid duplicates.

```sh
dest="$PWD/.agents/skills"
(
  set -eu
  mkdir -p "$dest"
  for name in human-design human-design-fundamentals; do
    if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
      echo "Already present: $dest/$name. Review existing installation first." >&2
      exit 1
    fi
  done
  cp -R skills/human-design skills/human-design-fundamentals "$dest/"
)
```

Open a fresh Codex session in the target project. In the IDE or CLI, type `$` and check that both names appear. See [OpenAI's skill guide](https://developers.openai.com/codex/skills/) for locations and activation.

- Try `$human-design` alone. Expect a question about the task.
- In a test project, ask for a local React spacing change without mentioning a skill. Look for Human-Design Fundamentals in the activity. A backend-only request should not start a design workflow.
- Ask for a read-only audit. Verify that no app files changed.

Selection depends on the host. If ordinary UI prompts miss the fundamentals skill, invoke `$human-design-fundamentals` directly or add this optional project instruction to your own AGENTS.md.

> For visible web interface changes use $human-design-fundamentals. Skip backend-only work. When $human-design is explicitly requested, follow the director once.

To uninstall, move only the two installed folders out of the discovery directory and restart the session. To update, retain the old copies outside discovery and repeat the installation. Keep project decisions separate from the package.

## What ships

- [Human-Design director](skills/human-design/SKILL.md) and [fundamentals](skills/human-design-fundamentals/SKILL.md)
- [Reference library and worked adaptations](skills/human-design/references/library.md), [JSON example](skills/human-design/assets/profile.json) and [design memory template](skills/human-design/assets/decision.md)
- [Design guidance by task](skills/human-design-fundamentals/references/knowledge.md) and [verification checks](skills/human-design-fundamentals/references/checks.md)

The agent uses the current environment's browser and inspection tools. Without them, expect a labeled static comparison, explicit evidence gaps and no claims of visual verification. There is no bundled browser, background crawler or requirement for Superpowers at runtime. Approved, durable decisions stay in project docs or `.human-design/DESIGN.md`.

## Verify the package

Run `python3 tests/check.py` from this folder or `python3 tests/check.py "$dest"` after installing. The checks validate local links and evidence records. See [behavior scenarios](tests/scenarios.md) and [evaluation notes](tests/results.md) for separate agent tests.

## Try a sample

Open [the returns comparison](examples/returns.html) in a browser. Switch between a queue, evidence review and guided confirmation. Turn on the simulated failure to try retry behavior. All data and interactions stay local.
