# Design

## Context

See proposal.md for motivation. What I found in the 57 animals, comparing each drawing across its 8 colors:

- **face and full:** the shapes are identical in every color. Only color values and gradient id prefixes differ.
- **small:** the same, except `maca-tobiano`. The renderer merges neighboring shapes that have the same color value, and two of its shades are equal in only some colors.
- Two parts can share a color value in one color and not in another (245 cases). A simple "replace this value with that one" table is therefore not enough.

## Goals / Non-Goals

**Goals:**
- One source for each drawing's shapes, still viewable as a normal SVG on GitHub.
- No visible change to any avatar.

**Non-Goals:**
- Computing colors at runtime.
- Making the SVG files themselves smaller, for example with shorter paths.

## Decisions

**Artwork: the default-color SVG plus a color file.** `assets/<style>/<animal>.svg` stays as it is and is the only copy of the shapes. `assets/<style>/colors/<animal>.json` holds, for each of the 8 colors, the values in the order they appear in that SVG. Alternative: a template file with placeholders. Rejected, because it couldn't be opened as an image, or would need a second copy of the shapes.

**Package: a template plus palettes.** `scripts/build.js` gives a numbered slot to each distinct combination of 8 values, and writes modules shaped like `{ svg, colors }`: `svg` has slot placeholders and `colors` has one compact string per color. `avatar()` fills the slots with a single `replace`. Types describe this shape as an implementation detail, and the README doesn't document it.

**Palettes, not color math.** Storing the values costs little after compression and reproduces today's colors exactly. Calculating them would need color-space code in the library. Custom colors could still be added later without breaking this API.

**Seed mapping doesn't change.** The animal and seed-chosen color come from the same hash steps as now. `color` only replaces the second step.

**Unknown colors throw.** Otherwise a typo would produce an SVG with broken colors. The check uses the palette's own keys, so names like `constructor` are rejected too.

**React uses a `color` prop.** The HTML `color` attribute does nothing on `<img>`, so taking the name costs nothing. The type leaves out the inherited one.

**`small.py` merges neighbors only when they match in every color.** This gives each drawing the same shapes in all 8 colors.

## Risks / Trade-offs

- [The color file could get out of step with its SVG] → The build fails if the number of values differs between them.
- [Direct access such as `llama.red` is gone] → The README shows the `color` option instead.

## Migration Plan

Before deleting `papers/`, record a checksum of every avatar the current version generates. After the conversion, compare all 1,368 outputs. They must match byte for byte, except `maca-tobiano` in small, which is compared as an image. `papers/` for the original 40 animals also stays in the git history.
