# avatar-generation Specification

## Purpose

Gives any app a repeatable origami animal avatar, as an SVG string, for a seed such as a user id.

## Requirements

### Requirement: Same seed, same avatar
The function SHALL return the same SVG string every time for the same seed, set of animals and color option.

#### Scenario: Repeated call
- **WHEN** the function is called twice with seed `user-123` and the face style
- **THEN** both results are identical

#### Scenario: Number and text seeds
- **WHEN** the function is called with the number `7` and then with the text `"7"`
- **THEN** both results are identical

### Requirement: Same animal in every style
The function SHALL choose the same animal and color for a seed in every full style.

#### Scenario: Two styles
- **WHEN** the function is called with the same seed for the face style and the full style
- **THEN** both results show the same animal in the same color

### Requirement: Color chosen by the seed
The function SHALL choose one of the 8 paper colors (red, green, purple, orange, cyan, gray, yellow and blue) from the seed when no color is given.

#### Scenario: No color given
- **WHEN** the function is called for many different seeds without a color
- **THEN** every animal appears in every one of the 8 paper colors

### Requirement: Color chosen by the caller
The function SHALL use the given color when it is one of red, green, purple, orange, cyan, gray, yellow, blue or original, without changing which animal the seed gets.

#### Scenario: Color given
- **WHEN** the function is called with seed `user-123` and color `red`
- **THEN** the result is the red version of the animal that `user-123` gets without a color

### Requirement: Unknown colors are rejected
The function SHALL throw an error that names the rejected value and lists the valid colors when the given color is not one of the 9.

#### Scenario: Misspelled color
- **WHEN** the function is called with color `rde`
- **THEN** it throws an error that contains `rde` and the 9 valid colors

#### Scenario: Name inherited from objects
- **WHEN** the function is called with color `constructor`
- **THEN** it throws the same kind of error

### Requirement: Chosen animals
The function SHALL choose only from the animals the caller passes.

#### Scenario: One animal
- **WHEN** the function is called with a set holding only the llama
- **THEN** the result is a llama for every seed

### Requirement: Avatars can share a page
Avatars that look different SHALL NOT share internal ids, so that several can be inlined on one page.

#### Scenario: Every avatar inlined together
- **WHEN** all animals in all colors and styles are generated
- **THEN** no id appears in two different avatars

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

### Requirement: Adding an animal keeps other avatars
When an animal is added to a set, each seed SHALL either keep its animal or get the added one.

#### Scenario: One animal added
- **WHEN** many seeds are tried with a set, and again after one animal is added to it
- **THEN** every seed whose animal changed now has the added animal

#### Scenario: Few seeds change
- **WHEN** one animal is added to a set of 57
- **THEN** fewer than 4% of 5,000 seeds change animal

### Requirement: Removing an animal keeps other avatars
When an animal is removed from a set, only the seeds that had that animal SHALL change.

#### Scenario: One animal removed
- **WHEN** many seeds are tried with a set, and again after one animal is removed from it
- **THEN** every seed that had another animal keeps it

### Requirement: Order and labels don't matter
The chosen animal SHALL NOT depend on the order of the animals in the set or on the labels the caller gives them.

#### Scenario: Reordered set
- **WHEN** the same animals are passed in a different order
- **THEN** every seed gets the same avatar

#### Scenario: Different label
- **WHEN** the caller passes the `lagarto-overo` animal under the label `lagartoOvero`
- **THEN** every seed gets the same avatar as with the original label

### Requirement: Color doesn't depend on the set
The color chosen by the seed SHALL be the same whichever animals are in the set.

#### Scenario: Different sets
- **WHEN** the same seed is used with the full face style and with a set of two animals
- **THEN** both avatars have the same color

### Requirement: Animals are shared out evenly
The function SHALL give each animal in a full style a similar share of seeds.

#### Scenario: Many seeds
- **WHEN** 20,000 different seeds are tried with a full style
- **THEN** every animal gets between 75% and 125% of an equal share

### Requirement: Natural colors on request
The function SHALL show the seed's animal in its natural colors when the color is `original`, in every style. It SHALL NOT choose `original` by itself.

#### Scenario: Original asked for
- **WHEN** the function is called with seed `user-123` and color `original`
- **THEN** the result is the animal that `user-123` gets without a color, in its natural colors

#### Scenario: No color given
- **WHEN** the function is called for many different seeds without a color
- **THEN** no result is in the natural colors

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
