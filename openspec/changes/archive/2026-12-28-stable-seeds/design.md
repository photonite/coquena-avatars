# Design

## Context

`avatar()` hashes the seed once. The remainder after dividing by the number of animals picks the animal, and the rest of the number picks the color. Both therefore depend on how many animals there are. See proposal.md for the effect.

## Goals / Non-Goals

**Goals:**
- Adding or removing animals affects as few people as possible.
- Keep the library small, with no dependencies.

**Non-Goals:**
- Preventing two people from getting the same avatar.
- Keeping the avatars that today's unreleased version gives.

## Decisions

**Highest score wins (rendezvous hashing).** The score is a hash of the seed and the animal's name. A new animal can only take the seeds where it beats the current winner, which gives the guarantees in the spec directly. Alternatives: keep the current method and never add animals outside a major version, which still reshuffles everyone at each major version; or a fixed table of slots, which must be planned and filled by hand.

**The name travels with the drawing.** `scripts/build.js` adds `name` to each animal's module, so an animal is `{ name, svg, colors }`. The score uses that name, not the caller's label. Otherwise `{ lagartoOvero }` and `"lagarto-overo"` would give different results.

**A stronger final mix.** The current hash barely changes when only the last letters differ, and the scores need to look unrelated. A standard 32-bit finishing step is added after the existing hash. The simulation used this and stayed as even as today: 318 to 379 seeds per animal, where an equal share is 345.

**The color uses its own hash of the seed.** It picks from the 8 colors directly, without using the number of animals.

**Ties go to the name that comes first alphabetically.** Ties are very rare, but without a rule the result would depend on the order of the set.

## Risks / Trade-offs

- [Each call hashes the seed once per animal: about 8 microseconds for 58 animals, measured] → Fine for pages with thousands of avatars. No cache is needed.
- [Renaming an animal after release changes the avatars of the people who have it] → Record it in `CLAUDE.md`, and settle all names before the first release.
- [Adding colors later would still reshuffle colors] → Accepted. The 8 colors are considered final.
