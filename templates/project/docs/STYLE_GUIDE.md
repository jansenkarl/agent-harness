# Style guide — customize before adoption

The owner's binding preferences for this product's look, feel and interaction.
Read it before any change to what users see or touch; follow it so each request
matches the last. Replace every prompt below with the owner's actual choices, and
delete sections that do not apply. If the product has no user interface, say so
here in one line and keep the file.

**Source of truth:** name the files that implement these rules (design tokens,
theme, shared components). When the code and this guide differ, fix one of them
in the same change.

## 1. Audience and principles

- Who uses the product, where, and what they must be able to do at a glance.
- The intended character (for example: calm and dense, premium, playful).
- Reference products or screenshots the owner likes, and what to take from them.
- Reuse existing components before inventing new ones; a new pattern needs a
  reason the current ones cannot cover, and is added to this guide.

## 2. Color

Use named tokens (CSS variables, asset-catalog colors, theme constants), never
literal colors in components. Color carries meaning, not decoration.

| Token | Use | Light | Dark |
| --- | --- | --- | --- |
| `background` | Page or window | | |
| `surface` | Cards, panels, tables | | |
| `text` / `text-secondary` | Body / labels and help | | |
| `border` | Dividers, outlines | | |
| `accent` | Primary action, selection, focus, links | | |
| `success` / `warning` / `danger` | Status and destructive actions | | |

- Themes supported (light, dark, follow system) and the default.
- Minimum contrast (for example WCAG AA: 4.5:1 for text, 3:1 for large text and
  controls). State is never shown by color alone; add a symbol, label or shape.

## 3. Typography

- Typefaces (or the system font) and where each is used.
- Type scale: title, heading, body, caption, with sizes and weights.
- Case for labels and buttons (sentence case, title case or uppercase).
- Numbers: tabular figures, units and formatting.
- Support for user text-size settings.

## 4. Layout and spacing

- Spacing scale (for example 4, 8, 12, 16, 24, 32) and corner radii.
- Grid, maximum content width, breakpoints or window sizes and orientations.
- Navigation pattern (sidebar, tabs, toolbar) and where actions live.

## 5. Buttons and controls

| Role | Use | Look |
| --- | --- | --- |
| Primary | The one main action in a view | |
| Secondary | Other actions | |
| Destructive | Delete, revoke, discard | |
| Quiet / link | Low-emphasis or inline actions | |

- Sizes, minimum touch or click target (for example 44 pt), icon-only buttons
  and their accessible labels.
- Hover, pressed, focused, disabled and loading states.
- Order of buttons in dialogs and forms, and which one is the default.

## 6. Forms, feedback and states

- Inputs, labels, help text, validation timing and error messages.
- Dialogs and confirmations: when to ask, and when to just act (with undo).
- Empty, loading and error states; notifications and their duration.
- Wording: voice, tone, and terms the product always (or never) uses.

## 7. Icons, imagery and motion

- Icon set, sizes and stroke; when to pair icons with text.
- Imagery or illustration style.
- Motion: durations, easing, and respect for reduced-motion settings.

## 8. Accessibility and review

- Keyboard and screen-reader support, focus order and visible focus.
- What to check before a visible change is complete: both themes, smallest and
  largest supported screens, text-size extremes, and screenshots where useful.

## 9. Known deviations

List screens that do not yet follow this guide and the plan for each. Do not add
new deviations without the owner's approval.
