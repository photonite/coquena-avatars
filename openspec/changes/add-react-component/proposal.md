# Proposal

## Why

React apps can use `avatar()` today only by building a data URI or using `dangerouslySetInnerHTML`. The owner wants a ready-made React component in the first published version.

## What Changes

- Add `coquena-avatars/react`, which exports an `Avatar` component that shows the avatar for a seed as an image.
- Add `react` as an optional peer dependency, so people who don't use React install nothing extra.
- Document the component in the README and add the `react` keyword.
- Remove `"private": true` from `package.json`, so the first version can be published.

Out of scope: components for other frameworks, and changes to `avatar()` or the artwork.

## Capabilities

### New Capabilities
- `react-avatar`: showing a seed's avatar in a React app, including its size, alternative text and image attributes.

### Modified Capabilities

None.

## Impact

- New files: `src/react.js`, `src/react.d.ts`, `test/react.test.js`.
- `package.json`: `./react` export, optional `react` peer dependency, `react` and `react-dom` as dev dependencies, keyword, `private` removed.
- `README.md` and `CLAUDE.md`.
- The main entry and its users are unaffected.
