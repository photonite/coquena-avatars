# coquena-avatars

Handoff from a claude.ai project chat (2026-12-28). A JS/TS avatar library to publish on npm: origami SVG avatars of 58 animals of Argentina.

## Decided by the owner
- Package and repo name: `coquena-avatars` (unregistered on npm when checked 2026-12-28; not reserved until published).
- GitHub: https://github.com/photonite/coquena-avatars
- The set is "animals of Argentina", not "native to": the alpaca and llama are domestic Andean animals.
- Three styles: full, small and face. The low-poly style was removed before the first release.
- License: MIT for code (`LICENSE`), CC BY 4.0 for artwork (`LICENSE-ARTWORK`).
- The first version includes a React component.
- Animal names are permanent once published: the name decides which seeds get the animal. Still open before the first release: whether to rename `armadillo` (`mulita` fits the drawing best).
- Changes are planned with OpenSpec (`openspec/`).

## Suggested in chat, not yet confirmed
- GitHub description: "🦙 Origami SVG avatars of 58 animals of Argentina, in 3 styles and 8 colors. Named after Coquena, guardian of the animals in Andean folklore."
- npm description: "Origami SVG avatars of animals of Argentina, for JavaScript and TypeScript."
- Topics/keywords: avatar, avatars, svg, origami, animals, argentina, typescript, javascript, avatar-generator (add `react` with the React component).
- README credits the Coquena legend respectfully (it is living belief in the Puna of Salta and Jujuy).

## State
Package set up, not published: `src/index.js` (the `avatar` function, types beside it), `src/react.js` (the optional `Avatar` React component), `scripts/build.js` (generates `dist/` from `assets/`), tests, README. `npm test` builds and tests. ESM only, no runtime dependencies.

Styles are imports, not strings (`avatar(seed, { style: face })`), so a bundle holds only the styles it uses. The seed picks the color unless `color` is passed.

Ready to publish with `npm publish` once `armadillo` is settled.

## Assets
`assets/<style>/<animal>.svg` is the default color; `assets/<style>/colors/<animal>.json` lists its color values in all 8 colors, in the order the SVG uses them. 58 SVGs and 58 color files per style. File names match across styles. `scripts/build.js` packs each pair into one template with palettes, and fails if they don't match.

| Folder | Style | Use |
|---|---|---|
| svg | full origami | above about 48px |
| svg-small | simplified origami | up to about 48px |
| svg-face | faces (13 animals keep the whole body) | clearest at 20-28px |

Colors: red, green, purple, orange, cyan, gray, yellow, blue.

Watch package size. Allow importing one style or animal, and keep the bundle tree-shakeable. Some SVGs contain ids; if inlining several on a page, check they do not collide.

## Drawing source
`tools/drawing-source/` holds the Python generator (needs shapely). `build.py` writes svg, svg-small and svg-face to its parent folder, in the same format as `assets/`. Needs a recent shapely (2.2 works, an older one failed).
