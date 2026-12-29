# Design

## Context

The library is plain JavaScript modules that already run in a browser. `dist/` is generated and not in git, and a style is one file that imports 58 small ones. The repo is public with no GitHub Pages site or workflows yet. The page depends on the `stable-seeds` change.

## Goals / Non-Goals

**Goals:**
- One page, quick to load, with little to maintain.
- The page always shows the library as it is on `main`.

**Non-Goals:**
- A framework, a design system or several pages.
- Automated browser tests in the workflow. Browser checks are done while building the page.

## Decisions

**Plain HTML, CSS and JavaScript in `site/`.** `index.html` holds the structure and styles, `main.js` the behavior, and `text.js` the texts and animal names in both languages. Alternative: React or Vite. Rejected, because one page with a handful of controls doesn't need them.

**`esbuild` bundles the page.** `npm run site` builds the library, then the page into `site/dist/`, which git ignores. The face style is in the first load. Small and full load only when chosen, because full is about 180 kB gzipped. Alternative: serve `dist/` directly. Rejected, because it means about 60 requests per style.

**GitHub Actions publishes to Pages.** One workflow has a test job for pushes and pull requests, and a publish job that needs the test job and runs only on `main`. Alternative: load the library from a public CDN. Rejected, because it only works after the npm release and breaks the rule about other sites.

**The choices live in the link's `#` part**, as in `#name=Ana&color=red&style=full`. Browsers don't send that part to the server. `URLSearchParams` reads it without failing on damaged text. Unknown colors and styles are ignored.

**Avatars are shown as `<img>` with data URIs, and names are only ever written as text.** Nothing typed or taken from a link is inserted as HTML. The code samples write the name with `JSON.stringify`, and the React sample uses `seed={...}` so that quotes stay valid.

**PNG is made in the browser** by drawing the SVG on a 512 pixel canvas. No server is needed.

**Names in `text.js` are checked by a test.** Every animal must have a Spanish and an English name, and the Spanish one must match the label inside the SVG. Adding an animal without its names then fails the tests.

**The larger view uses the browser's own `<dialog>`**, which already handles Escape and keyboard focus.

**Animals in the grid are shown in the chosen color**, or in the 8 colors in turn when the color comes from the name.

## Risks / Trade-offs

- [The page shows `npm install coquena-avatars` before the package is published] → Publish to npm before sharing the page widely.
- [English names or the text about Coquena could be wrong or insensitive] → Take names from common field-guide usage, keep the text close to the README, and have the owner review both languages.
- [A shared link shows the name to anyone who has it] → Say so next to the copy button.
- [People may miss the credit when they use a downloaded avatar] → Show the credit line beside the download and include it in the page footer.

## Migration Plan

Nothing is replaced. To undo it, turn off GitHub Pages in the repo settings.
