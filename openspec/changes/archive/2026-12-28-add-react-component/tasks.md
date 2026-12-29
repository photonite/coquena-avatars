# Tasks

## 1. Component

- [x] 1.1 In `package.json`, add the `./react` export, the optional `react >=18` peer dependency, `react` and `react-dom` as dev dependencies and the `react` keyword; verify `npm install` succeeds
- [x] 1.2 Add `src/react.js` and `src/react.d.ts` with the `Avatar` component, and `test/react.test.js` covering every scenario of the `react-avatar` spec except "No React installed"; verify `npm test` passes
- [x] 1.3 Add a React section to `README.md` with usage, `alt` guidance and the `data:` CSP note; verify the example renders as written

## 2. Release readiness

- [x] 2.1 Remove `"private": true` from `package.json` and update the State section of `CLAUDE.md`; verify `npm publish --dry-run` succeeds
- [x] 2.2 Install the packed tarball in an empty project without React; verify no React package is added, and the core function and a style import work
- [x] 2.3 In a project with React and TypeScript, install the packed tarball; verify `Avatar` type-checks under `nodenext` and `bundler` resolution, and rejects a missing `seed` or `animals`
