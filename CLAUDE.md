# coquena-avatars

Handoff from a claude.ai project chat (2026-12-28). A JS/TS avatar library to publish on npm: origami SVG avatars of 40 animals native to Argentina.

## Decided by the owner
- Package and repo name: `coquena-avatars` (unregistered on npm when checked 2026-12-28; not reserved until published).
- GitHub: https://github.com/photonite/coquena-avatars
- License: MIT for code (`LICENSE`), CC BY 4.0 for artwork (`LICENSE-ARTWORK`).
- The first version includes a React component.
- Changes are planned with OpenSpec (`openspec/`).

## Suggested in chat, not yet confirmed
- GitHub description: "🦙 Origami SVG avatars of 40 animals native to Argentina, in 4 styles and 8 colors. Named after Coquena, guardian of the animals in Andean folklore."
- npm description: "Origami SVG avatars of animals native to Argentina, for JavaScript and TypeScript."
- Topics/keywords: avatar, avatars, svg, origami, animals, low-poly, argentina, typescript, javascript, avatar-generator (add `react` with the React component).
- API idea: `avatar("user-123", { style: "face" })`, always the same animal for the same seed.
- README credits the Coquena legend respectfully (it is living belief in the Puna of Salta and Jujuy).

## State
Package set up, not published: `src/index.js` (the `avatar` function, types beside it), `scripts/build.js` (generates `dist/` from `assets/`), tests, README. `npm test` builds and tests. ESM only, no dependencies.

Styles are imports, not strings (`avatar(seed, { style: face })`), so a bundle holds only the styles it uses.

Before publishing: ship the React component (OpenSpec change `add-react-component`), which also removes `"private": true` from package.json.

## Assets
`assets/<style>/<animal>.svg` is the default color; `assets/<style>/papers/<animal>-<color>.svg` is each color. 360 files per style, 1,440 total. File names match across styles.

| Folder | Style | Use |
|---|---|---|
| svg | full origami | above about 48px |
| svg-small | simplified origami | up to about 48px |
| svg-face | faces (8 animals keep the whole body) | clearest at 20-28px |
| svg-lowpoly | low poly | finished last, not reviewed in detail |

Colors: red, green, purple, orange, cyan, gray, yellow, blue.

Watch package size: all 1,440 files are several MB uncompressed. Allow importing one style or animal, and keep the bundle tree-shakeable. Some SVGs contain ids; if inlining several on a page, check they do not collide.

## Drawing source
`tools/drawing-source/` holds the Python generator (needs shapely; lowpoly.py also needs numpy and scipy). `build.py` writes svg, svg-small and svg-face to its parent folder. `lowpoly.py` is not wired into `build.py`.
