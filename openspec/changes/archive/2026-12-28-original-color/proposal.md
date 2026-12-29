# Original color

## Why

The 8 colors are paper colors. People also want to see each animal as it looks in nature.

## What Changes

- A ninth color, `original`, shows each animal in its natural colors, in all 3 styles.
- It is used only when asked for. Seeds keep choosing among the 8 paper colors, so no existing avatar changes.
- The gallery page offers it beside the other colors.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `avatar-generation`: accepts `original` as a color.

## Impact

The drawing source gets a natural palette per animal, the color files in `assets/` get a ninth line, and the function, types, page, tests and README are updated. Each style gets slightly larger.
