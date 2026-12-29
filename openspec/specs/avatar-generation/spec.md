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
The function SHALL choose one of the 8 colors from the seed when no color is given.

#### Scenario: No color given
- **WHEN** the function is called for many different seeds without a color
- **THEN** every animal appears in every one of the 8 colors

### Requirement: Color chosen by the caller
The function SHALL use the given color when it is one of red, green, purple, orange, cyan, gray, yellow or blue, without changing which animal the seed gets.

#### Scenario: Color given
- **WHEN** the function is called with seed `user-123` and color `red`
- **THEN** the result is the red version of the animal that `user-123` gets without a color

### Requirement: Unknown colors are rejected
The function SHALL throw an error that names the rejected value and lists the valid colors when the given color is not one of the 8.

#### Scenario: Misspelled color
- **WHEN** the function is called with color `rde`
- **THEN** it throws an error that contains `rde` and the 8 valid colors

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
Importing one style or one animal SHALL NOT bring in the artwork of other styles or animals.

#### Scenario: One animal bundled
- **WHEN** an app that imports only the function and the face-style llama is bundled
- **THEN** the bundle holds no other animal's drawing
