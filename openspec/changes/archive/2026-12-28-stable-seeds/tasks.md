# Tasks

## 1. Seed method

- [x] 1.1 Add `name` to the animal modules in `scripts/build.js` and to the `Animal` type; verify that all 58 modules in each style carry their file name
- [x] 1.2 Choose the animal by score and the color from the seed alone in `src/index.js`, with tests for every new scenario in the `avatar-generation` spec; verify that `npm test` passes, with the pinned avatar for `user-123` updated once
- [x] 1.3 Update the note about changing sets in `README.md`, the comment in `src/index.js`, and `CLAUDE.md` with the rule that names are permanent after release; verify that no text still says that reordering changes avatars

## 2. Whole package

- [x] 2.1 Install the packed tarball in a separate TypeScript and React project; verify that it type-checks and that the component and the function give the same avatar
