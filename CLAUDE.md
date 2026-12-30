# coquena-avatars

Handoff from a claude.ai project chat (2026-12-28). A JS/TS avatar library on npm: origami SVG avatars of 107 animals of Argentina.

## Decided by the owner
- Package and repo name: `coquena-avatars`, on npm since 0.1.0 (2026-12-29).
- GitHub: https://github.com/photonite/coquena-avatars
- The set is "animals of Argentina", not "native to": the alpaca and llama are domestic Andean animals.
- Three styles: full, small and face. The low-poly style was removed before the first release.
- License: MIT for code (`LICENSE`), CC BY 4.0 for artwork (`LICENSE-ARTWORK`).
- The first version includes a React component.
- Animal names are permanent once published: the name decides which seeds get the animal. `armadillo` was renamed `mulita` before the first release.
- Changes are planned with OpenSpec (`openspec/`).

## Suggested in chat, not yet confirmed
- GitHub description: "🦙 Origami SVG avatars of 107 animals of Argentina, in 3 styles and 8 colors. Named after Coquena, guardian of the animals in Andean folklore."
- npm description: "Origami SVG avatars of animals of Argentina, for JavaScript and TypeScript."
- Topics/keywords: avatar, avatars, svg, origami, animals, argentina, typescript, javascript, avatar-generator (add `react` with the React component).
- README credits the Coquena legend respectfully (it is living belief in the Puna of Salta and Jujuy).

## State
0.1.0 is on npm. 0.2.0 redraws the animals to match their real species (eyes, ears, bills, crests, markings, natural colors), adds 21 animals (`new-animals` change, `species.md` says which were left out and why) and is ready to publish with `npm publish`. `src/index.js` (the `avatar` function, types beside it), `src/react.js` (the optional `Avatar` React component), `scripts/build.js` (generates `dist/` from `assets/`), tests, README. `npm test` builds and tests. ESM only, no runtime dependencies.

`variant` is an imported set of animals, not a string (`avatar(seed, { variant: face })`), so a bundle holds only what it uses. Sets: a style, a group (`face/birds`), or animals by camel-case name from a style. The README sizes are checked by `test/size.test.js`. The seed picks the color unless `color` is passed.

## Gallery page
`site/` is the public page (https://photonite.github.io/coquena-avatars/), plain HTML and JavaScript in Spanish and English. `npm run site` builds it into `site/dist/`; serve that folder to try it. `.github/workflows/site.yml` runs the tests and publishes from `main`. A new animal needs its two names in `site/text.js`, a group in `assets/groups.json` and its import name in the README, or the build or tests fail.

## Assets
`assets/<style>/<animal>.svg` is the default color; `assets/<style>/colors/<animal>.json` lists its color values in all 9 colors, in the order the SVG uses them. 107 SVGs and 107 color files per style. File names match across styles. `scripts/build.js` packs each pair into one template with palettes, and fails if they don't match.

| Folder | Style | Use |
|---|---|---|
| svg | full origami | above about 48px |
| svg-small | simplified origami | up to about 48px |
| svg-face | faces (22 animals keep the whole body) | clearest at 20-28px |

Colors: red, green, purple, orange, cyan, gray, yellow, blue, and `original` (natural colors, set per animal in `tools/drawing-source/original.py`; the seed never picks it).

Watch package size. Allow importing one style or animal, and keep the bundle tree-shakeable. Some SVGs contain ids; if inlining several on a page, check they do not collide.

## Drawing source
`tools/drawing-source/` holds the Python generator (needs shapely). `build.py` writes svg, svg-small and svg-face to its parent folder, in the same format as `assets/`. Needs a recent shapely (2.2 works, 2.0.6 fails).

Eyes follow the real species, checked against photos (notes in the `authentic-eyes` change: `eyes.md`, and `body.md` for ears, bills, markings and colors): no frown unless the animal really has one. `small.py` enlarges small ink eyes by 1.4, so check the small and face styles after editing one.
