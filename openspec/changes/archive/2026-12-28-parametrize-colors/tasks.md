# Tasks

## 1. Baseline

- [x] 1.1 Save every current avatar (57 animals, 8 colors, 3 styles) outside the repo as the reference; verify there are 1,368

## 2. Artwork

- [x] 2.1 Convert `assets/`: fix `maca-tobiano` in small, write `assets/<style>/colors/<animal>.json`, and remove `papers/`; verify that rebuilding all 1,368 avatars from the new files matches the reference byte for byte, or as an image for `maca-tobiano` in small
- [x] 2.2 Update `small.py` and `build.py` to write the new format, including the preview pages; verify that `build.py` reproduces the face, small and full files in `assets/` exactly
- [x] 2.3 Update the Assets and Drawing source sections of `CLAUDE.md`; verify that the file counts match `assets/`

## 3. Library

- [x] 3.1 Update `scripts/build.js` to write `{ svg, colors }` modules and to fail when a color file doesn't match its SVG; verify that a deliberately shortened color file stops the build
- [x] 3.2 Add `color` to `avatar()` and its types, with tests for every scenario in the `avatar-generation` spec except the bundle one; verify that `npm test` passes and the pinned `user-123` avatar hasn't changed
- [x] 3.3 Add `color` to the React `Avatar` and its types, with tests for the new scenarios; verify that `npm test` passes
- [x] 3.4 Update `README.md`: the `color` option in both sections, the single-animal example, and measured sizes; verify that each example runs as written

## 4. Whole package

- [x] 4.1 Install the packed tarball in a separate TypeScript and React project; verify that types accept the 8 colors and reject others, that a one-animal bundle holds no other animal, and record the new download and bundle sizes
