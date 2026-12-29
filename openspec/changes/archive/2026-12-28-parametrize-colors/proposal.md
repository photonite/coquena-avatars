# Proposal

## Why

Each animal is stored as 8 complete drawings that differ only in color, so most of the package is repeated shapes: about 8 MB unpacked for 57 animals. Callers also can't ask `avatar()` for a color. This changes the public API, so it belongs before the first release.

## What Changes

- Store each drawing once per style, with a short list of colors for each of the 8 existing colors.
- Add an optional `color` to `avatar()` and to the React `Avatar`. Without it, the seed still chooses the color.
- **BREAKING** (nothing is published yet): an imported animal is no longer an object of 8 SVG strings, so `llama.red` goes away. Use `avatar(seed, { style: { llama }, color: "red" })`.
- Replace the 1,368 files in `assets/*/papers/` with one small color file per drawing.
- Every seed keeps the avatar it has now.

Out of scope: custom colors beyond the 8, and any change to how the animals look.

## Capabilities

### New Capabilities
- `avatar-generation`: getting an SVG avatar for a seed from a set of animals, including how its animal and color are chosen.

### Modified Capabilities
- `react-avatar`: the component accepts an optional color.

## Impact

- Library: `src/index.js`, `src/react.js`, their type files and `scripts/build.js`.
- Artwork: `assets/*/papers/` is removed, `assets/*/colors/` is added.
- Drawing source: `build.py` and `small.py` write the new format.
- Tests, `README.md` and `CLAUDE.md`.
