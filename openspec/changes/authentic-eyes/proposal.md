# Proposal

## Why

Many animals look angry. Nearly every species has the same narrow eye with a flat lid that slopes down toward the nose, whatever its real eyes look like. In the face style, 24 of the 32 faces drawn front-on have a slope of 11° or more, including gentle animals such as the guanaco and the huemul.

The eyes are not the only mismatch. Comparing each whole animal with photos showed other parts that belong to a different species: rabbit ears on the vizcacha and the quirquincho, a pale bill on the giant woodpecker, stripes instead of spots on the body of the gato montés.

## What Changes

- Give each animal the eyes and brows of its real species: shape, size, position and tilt, checked against reference photos.
- Remove the frown where the species has none (deer, camelids, rodents, otters, sea lion, armadillos, condor, cardinal and others).
- Keep a natural tilt in cats and foxes, with a more open eye.
- Keep a stern look where the species really has one, such as the harpy eagle, the great horned owl (`nacurutu`) and the horned frog (`escuerzo`).
- Correct the rest of the animal where it doesn't match: build, ears, horns, bills, crests, markings and natural colors.
- Check all 86 animals in the three styles, and edit only the ones that don't match.
- Release as 0.2.0, since 0.1.0 is already on npm. Existing avatars keep their animal and color; only the drawing changes.

Out of scope: the origami style, new poses except where the old one hid or misrepresented the species, added smiles, new animals and any API change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `avatar-generation`: adds requirements that an animal's eyes, body and natural colors match its real species.

## Impact

- Drawing source: `tools/drawing-source/faces.py`, `animals_*.py` the hand-made marks in `small.py`, and the natural colors in `original.py`.
- Generated artwork: the edited animals in `assets/svg`, `assets/svg-small` and `assets/svg-face`, with their color files.
- README sizes, if they move by more than 5%.
- The gallery page shows the new drawings when it is next published. Its code doesn't change.
- No change to the API, dependencies, animal names, or which seed gets which animal.
