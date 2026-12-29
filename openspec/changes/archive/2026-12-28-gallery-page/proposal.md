# Proposal

## Why

There is nowhere to see or try the avatars without installing the package. A public page lets anyone find their animal, lets developers judge the library quickly, and gives the owner a live place to review the drawings before the first release.

## What Changes

- Add a one-page site where typing a name shows its avatar at once.
- Let visitors choose a color, download the avatar as SVG or PNG, and copy a link that shows it.
- Show all 58 animals, each of which opens larger.
- Show developers how to install and use the library, with working JavaScript and React examples and an explanation of each parameter.
- Offer the page in Spanish and English, including English names for the animals.
- Tell the Coquena legend briefly, and credit the artwork.
- Publish the page to GitHub Pages on each push to `main`, after the tests pass. Tests also run on pull requests.

Out of scope: facts about each animal, custom colors, accounts, tracking, and a custom domain.

## Capabilities

### New Capabilities
- `gallery-page`: the public page for trying, browsing, downloading and sharing the avatars, and for learning how to use the library.

### Modified Capabilities

None.

## Impact

- New: `site/`, `.github/workflows/site.yml`, and `esbuild` as a development dependency.
- `package.json` gets a `site` script. The npm package's contents don't change.
- `README.md` links to the page.
- Depends on the `stable-seeds` change, which must be built first so that shared links keep showing the same animal.
- The owner has to turn on GitHub Pages once in the repo settings.
