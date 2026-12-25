# Delivery checks

Choose checks by what can regress. Keep notes proportional to the change.

## Before editing

- Identify the action that must still work, the trigger and the visible success state. For a redesign, record the path, key states, viewport and a baseline capture when available. Use safe sample records. Don't submit real transactions to test a layout.
- Trace shared component callers, theme aliases, breakpoints and style precedence. Reuse native controls and existing primitives. For plain CSS, scope the rule to the component and use current variables. For Tailwind, inspect the actual version, theme and nearby classes before choosing utilities. Avoid generated class fragments and global resets.
- Preserve React state ownership, keys, labels, form submission, route state, keyboard handling and loading semantics. Separate layout from data logic. Prefer the smallest existing primitive over introducing a dependency. Check both themes when present.

## Check and refine

1. Run applicable local checks from the project instructions. Distinguish test, type, build and lint results.
2. Inspect the rendered change. Use the app's actual breakpoints and test just either side. For full pages include phone, tablet and desktop, for example 375, 768 and 1440 CSS px wide. Report sizes actually inspected. Check sticky overlays, scrolling and long translated names. Inspect zoom and text wrapping separately.
3. Exercise the main task by keyboard and pointer, including entry, submission, recovery and return. Test relevant loading, empty, error, denied and disabled states. Check narrow controls on touch, visible focus, accessible names, contrast and reduced motion. Use real assistive technology before claiming a screen reader pass.
4. Compare against the chosen direction and baseline. Remove decoration only when it competes with the task. Check the effect of changes on adjacent content. Make up to three local correction passes, rerunning affected checks each time. End early if clear. Escalate any remaining risky change.
5. When a browser is unavailable, provide a scoped code review and identify untested layouts and actions. If a check failed, give its name and effect. Never infer a visual pass from source code.

Reference implementation guidance from [React on preserving state](https://react.dev/learn/preserving-and-resetting-state) and [Tailwind on class detection](https://tailwindcss.com/docs/detecting-classes-in-source-files).
