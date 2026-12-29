# Variant and subsets

## Why

With 86 animals, the full style adds about 306 kB gzipped to an app. Apps that need only a few animals must import them one by one, and nothing shows them what they would save. The option is also called `style` in the function and `animals` in React. Both should change before the first npm release, while it breaks nobody.

## What Changes

- **BREAKING**: `style` in the function and `animals` in the React component are both renamed `variant`. It still takes an imported set, not a text name.
- Animals can be imported by name from a style: `import { llama, gatoAndino } from "coquena-avatars/face"`.
- Each style has three ready-made groups: `mammals` (48), `birds` (27) and `others` (11 reptiles, frogs and fish).
- Passing something that isn't a set of animals, such as `variant="face"`, gives an error that says what to import.
- The README is rewritten around choosing a style and animals, with measured sizes and speed.
- The gallery page's Code tab uses the new name and explains the import options.

Out of scope: choosing a style by text, loading animals on demand, groups by habitat, and any change to the drawings or to how a seed picks an animal.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `avatar-generation`: importing animals by name or by group, rejecting values that aren't a set, and published sizes that stay true.
- `react-avatar`: the set of animals is given as `variant`.

## Impact

`src/`, the types, `scripts/build.js`, a new list of groups, tests, README, CLAUDE.md, and the Code tab in `site/`. No new dependencies. Existing import paths keep working.
