# Proposal

## Why

An animal is chosen by its position in the list, so adding one animal to the 58 changes the avatar of about 98% of seeds. The set has grown three times already and will probably grow again. Changing the method after the first release would itself change nearly everyone's avatar, so it has to happen now.

## What Changes

- Choose the animal by score: each animal gets a score from the seed and its own name, and the highest wins. In a simulation with 20,000 seeds, adding one animal changed 1.6% of them.
- Choose the color from the seed alone, so it never depends on which animals are in the set.
- The order of the animals in a set no longer matters.
- **BREAKING** (nothing is published yet): almost every seed gets a different avatar than it does today.

Out of scope: renaming animals, and changing the drawings or colors.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `avatar-generation`: new guarantees about which avatars stay the same when a set of animals changes.

## Impact

- `src/index.js`, `src/index.d.ts`, `scripts/build.js`, `test/index.test.js`, `README.md` and `CLAUDE.md`.
- From the first release on, an animal's name decides who gets it, so renaming an animal changes avatars.
- The planned gallery page depends on this, because its share links hold only a name.
