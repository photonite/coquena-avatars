# Spec Delta

## ADDED Requirements

### Requirement: Animals imported by name
Each style SHALL let an app import any of its animals by name in one import, with hyphenated names written in camel case.

#### Scenario: Hyphenated name
- **WHEN** an app imports `llama` and `gatoAndino` from the face style
- **THEN** it gets the same two animals as the single imports `face/llama` and `face/gato-andino`

#### Scenario: Every animal
- **WHEN** the named imports of a style are listed
- **THEN** there is exactly one for each animal in the style

### Requirement: Groups of animals
Each style SHALL offer the groups `mammals`, `birds` and `others`, which work anywhere a full style does.

#### Scenario: One group
- **WHEN** the function is called for many seeds with the face style's birds
- **THEN** every result is a bird

#### Scenario: Groups cover the style
- **WHEN** the three groups of a style are put together
- **THEN** every animal of the style appears exactly once

### Requirement: Values that aren't a set are rejected
The function SHALL throw an error that shows how to import a set when the variant is missing, empty or not a set of animals.

#### Scenario: Style given as text
- **WHEN** the function is called with the variant `"face"`
- **THEN** it throws an error that says to import the style from `coquena-avatars/face`

#### Scenario: No variant
- **WHEN** the function is called without a variant, or with an empty set
- **THEN** it throws the same kind of error

### Requirement: Published sizes are true
The bundle sizes in the README SHALL be within 5% of the measured sizes.

#### Scenario: Artwork grows
- **WHEN** a change makes a listed bundle more than 5% larger or smaller than the README says
- **THEN** the tests fail and name the size to update

## MODIFIED Requirements

### Requirement: Only imported artwork is bundled
Importing one style, one group, one animal, or some animals by name SHALL NOT bring in the artwork of other styles or animals.

#### Scenario: One animal bundled
- **WHEN** an app that imports only the function and the face-style llama is bundled
- **THEN** the bundle holds no other animal's drawing

#### Scenario: Animals imported by name
- **WHEN** an app that imports only `llama` and `puma` by name from the face style is bundled
- **THEN** the bundle holds the drawings of those two animals and no others

#### Scenario: One group bundled
- **WHEN** an app that imports only the face style's birds is bundled
- **THEN** the bundle holds no mammal's drawing
