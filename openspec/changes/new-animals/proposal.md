# Proposal

## Why

The owner listed 33 more animals to consider, and later three penguins. Some fill real gaps: the set had no shark, bat, sea turtle, gecko or macaw. Version 0.2.0 already changes every drawing and isn't published yet, so adding animals now means users see one change instead of two.

## What Changes

- Add 21 animals in the three styles and nine colors, for 107 in total: 8 mammals, 7 birds and 6 others.
- Give each one a pose, build or marking that sets it apart from its nearest look-alike without color.
- Keep the look of the set: folded paper, few large planes, simple eyes, no drawn outlines or mouth lines.
- Leave out animals that don't live in Argentina, that look the same as one we have, or whose species isn't clear (see `species.md`).

Adding 21 animals moves about 1 in 5 of the seeds of an app that uses the whole set. Apps that pass their own set keep their avatars.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `avatar-generation`: adds the rule for which animals belong in the set.

## Impact

- Drawing source: the new `animals_i.py`, and entries in `faces.py`, `small.py`, `original.py` and `build.py`.
- Artwork: 21 SVGs and 21 color files per style. The first 86 animals don't change.
- `assets/groups.json`, the names in `site/text.js`, the README lists, sizes and picture, and the counts in the tests.
- No API change. The new names are permanent once 0.2.0 is published.
