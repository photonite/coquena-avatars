# Tasks

## 1. Setup

- [x] 1.1 Create a Python environment outside the repository with shapely 2.2, run the unmodified generator, and verify its three SVG folders match `assets/` exactly
- [x] 1.2 Save sheets of all 86 animals in the three styles outside the repository as the "before" images, and verify each sheet shows 86 animals

## 2. Test animals

- [x] 2.1 Study photos of the guanaco, huemul, puma, zorro gris, lobo marino and ñacurutú, and verify `eyes.md` has the eye notes and at least two photo links for each
- [x] 2.2 Redraw their eyes and brows in the drawing source, rebuild, copy the results to `assets/`, and verify `git status` lists only these six animals' artwork
- [x] 2.3 Compare before and after in the three styles, with the face style also at 20px and the small style at 28px, and verify each matches its notes and the spec scenarios
- [x] 2.4 Show the comparison to the owner and verify they approve the look before starting group 3

## 3. The other 80 animals

For each group: study photos, record notes and at least two links in `eyes.md`, edit only the animals that don't match, rebuild, copy to `assets/`, and compare the three styles as in 2.3.

- [x] 3.1 Other camelids and deer, and verify each has notes and a checked comparison
- [x] 3.2 Rodents, armadillos and peccary, and verify each has notes and a checked comparison
- [x] 3.3 Cats, foxes and other carnivores, including the separate yaguareté eyes in `small.py`, and verify each has notes and a checked comparison
- [x] 3.4 Remaining mammals, including the marine ones, and verify each has notes and a checked comparison
- [x] 3.5 Birds, and verify each has notes and a checked comparison
- [x] 3.6 Reptiles, frogs and fish, and verify each has notes and a checked comparison
- [x] 3.7 Verify `eyes.md` covers every animal in `assets/groups.json` exactly once

## 4. The whole animal

- [x] 4.1 Compare all 86 whole animals in natural colors with their photos, and verify `body.md` covers every animal in `assets/groups.json` exactly once
- [x] 4.2 Correct the mammals listed in `body.md`, and verify each against its photos in the three styles
- [x] 4.3 Correct the birds, reptiles and frog listed in `body.md`, and verify each against its photos in the three styles
- [x] 4.4 Check every face at 20px and every small drawing at 28px, and verify the corrected parts still read
- [x] 4.5 Redraw the 15 animals the owner named after the first review, and verify each against its photos in the three styles
- [x] 4.6 Compare the other 71 again for build, neck, legs, tail and face shape, redraw the ones that don't match, and verify each against its photos
- [x] 4.7 Cut every new eye to one or two flat shapes, and restore the first heads of the puma, the yaguareté and the yaguarundí without the frown
- [x] 4.8 Compare similar species side by side in natural colors and in one shared color, and verify each pair can be told apart without color

## 5. Release preparation

- [x] 5.1 Set the version to 0.2.0 in `package.json` and the lock file, correct the "not published" lines in `CLAUDE.md`, and verify no line still says the package is unpublished
- [x] 5.2 Run `npm test`, update any README size it names, and verify all tests pass
- [x] 5.3 Build the gallery page, open it, and verify the new drawings appear in the three styles and in the original colors
- [x] 5.4 Verify the final diff has no generator output or preview files under `tools/`, and that a fresh rebuild matches `assets/` exactly
- [ ] 5.5 Show the owner the before-and-after sheets of every edited animal and verify they approve them

## Workflow follow-up

- The owner publishes 0.2.0 to npm, with a note that the drawings changed but seeds keep their animal and color.
- Archive the change.
