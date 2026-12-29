# Tasks

## 1. Rename to variant

- [x] 1.1 Rename `style` to `variant` in the function and `animals` to `variant` in the component, with their types; verify the updated tests pass and types check in a TypeScript project
- [x] 1.2 Reject a missing, empty or text variant with an error that shows the import; verify with tests for `"face"`, no variant and `{}`

## 2. Import options

- [x] 2.1 Export every animal by camel-case name from each style, with types; verify a test compares them with the single imports
- [x] 2.2 Add `assets/groups.json` and build `mammals`, `birds` and `others` for each style; verify a test that the groups cover each style exactly once, and that the build fails for an unlisted animal
- [x] 2.3 Test with esbuild that names and groups bundle only their own animals; check Rollup and webpack once in a scratch project and record the result

## 3. README and page

- [x] 3.1 Rewrite the README: picture, quick example, styles, choosing animals, colors, React, metrics, list of animals with import names, Coquena and licenses; verify every code sample runs
- [x] 3.2 Add the size table and the test that keeps it within 5%; verify the test fails when a number is changed
- [x] 3.3 Update the Code tab in both languages with `variant` and the import options; verify the page's sample test and the browser checks pass
- [x] 3.4 Update CLAUDE.md with the new names and `assets/groups.json`; verify no old option name is left in the repo outside the archive

## 4. Final check

- [x] 4.1 Pack the library and use it in a clean project with every import form; verify all give the expected avatars and that no seed changed animal or color
