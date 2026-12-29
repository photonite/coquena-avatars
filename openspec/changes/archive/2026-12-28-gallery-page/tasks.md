# Tasks

## 1. Page foundation

- [x] 1.1 Add `esbuild`, the `site` script and a minimal `site/index.html` and `site/main.js` that show the avatar for a typed name; verify that `npm run site` builds it, that it works in a browser, and that the npm package's file list doesn't change
- [x] 1.2 Add `site/text.js` with the page texts and the 58 animal names in Spanish and English, with a test that no name is missing and that the Spanish names match the SVG labels; verify that `npm test` passes and that removing one name makes it fail

## 2. For everyone

- [x] 2.1 Add the color and style choices, loading small and full only when chosen; verify in a browser that the animal and color stay the same across styles
- [x] 2.2 Add the choices to the link, with copying and its fallback, and tests for reading good and damaged links; verify that a copied link opens the same avatar
- [x] 2.3 Add the SVG and PNG downloads with the credit line; verify that the SVG equals the library's output and that the PNG is 512 by 512 with transparent corners
- [x] 2.4 Add the grid of all animals and the larger view; verify that all 58 appear and that Escape closes the larger view
- [x] 2.5 Add the language switch and the browser-language default; verify that no text stays in the other language, and that the visitor's choices stay when switching

## 3. For developers

- [x] 3.1 Add the install command and the JavaScript and React samples that follow the choices, with tests that run the generated code for ordinary names and for names with quotes, line breaks and `<`; verify that each sample gives the avatar shown
- [x] 3.2 Add the Coquena text, the artwork credit and the links to GitHub and npm in both languages; verify that the text agrees with the README

## 4. Publishing

- [x] 4.1 Add `.github/workflows/site.yml` with the test job and the publish job; verify that the file is valid and that its commands succeed locally from a clean checkout
- [x] 4.2 Link the page from `README.md` and describe `site/` in `CLAUDE.md`; verify that the link uses the final address

## 5. Whole page

- [x] 5.1 Check the finished page in a browser: keyboard only, 320 pixels wide, both languages, readable contrast, and no requests to other sites or containing the name; verify each against the `gallery-page` spec

## Workflow follow-up

- The owner turns on GitHub Pages with "GitHub Actions" as the source, then the published page is checked at its public address.
- The owner reviews the Coquena text and the animal names in both languages.
