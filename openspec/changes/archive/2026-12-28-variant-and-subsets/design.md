# Design

## Context

`dist/<style>.js` imports 86 small modules and exports them as one default object. A bundler can't drop entries from that object, so using it always brings in the whole style. Single animals already have their own path.

A prototype with esbuild gave these gzipped sizes in kB, including the function:

| Animals | face | small | full |
|---|---|---|---|
| 1 | 1.8 | 1.9 | 5.2 |
| 5 | 4.6 | 6.5 | 19.2 |
| 10 | 8.3 | 10.9 | 34.4 |
| 20 | 14.5 | 20.0 | 64.5 |
| birds | 16.4 | 27.9 | 89.3 |
| mammals | 35.8 | 46.6 | 162.5 |
| all | 63.1 | 86.0 | 305.8 |

## Goals / Non-Goals

**Goals:** pay only for the animals used, with one import line and editor autocomplete.

**Non-Goals:** a build plugin, a command-line picker, or loading at run time.

## Decisions

**`variant` takes an imported value.** Text such as `"face"` would make the component import all three styles. The owner chose this earlier. Because people will still try the text form, it gets an error that shows the right import.

**Named exports live in the same file as the default export.** `dist/<style>.js` re-exports each animal in camel case beside the default object. When only names are imported, the bundler drops the object and the other animals. Alternative: a separate path for names. Rejected, because one path is easier to remember.

**Groups are default exports at `<style>/<group>`**, so they are imported exactly like a style: `import birds from "coquena-avatars/face/birds"`. Alternative: `import * as birds`. Rejected, because it is a second pattern to learn. Groups combine with `{ ...birds, llama }`.

**Membership is listed in `assets/groups.json`.** The build fails when an animal is in no group or in two, or when a group shares a name with an animal. The third group is called `others` because 11 reptiles, frogs and fish are too few to split.

**The README size table is checked by a test** that bundles each case with esbuild, already a development dependency. Speed is written as an approximate figure with the computer it was measured on, and isn't tested, because it varies by machine.

## Risks / Trade-offs

- [Changing a set changes which animal people get] → The README says to choose the set before launch, next to the import options.
- [Some bundlers or settings may not drop unused names] → The tests check esbuild. Rollup and webpack were checked by hand: two named imports bundled two animals. Single-animal imports remain as the sure way.
- [Group names become permanent paths] → Only three, with plain names.
- [Development servers may load all 86 files for one name] → Production bundles aren't affected; the README points to single imports.
