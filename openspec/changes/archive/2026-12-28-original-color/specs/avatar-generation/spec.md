# Spec Delta

## ADDED Requirements

### Requirement: Natural colors on request
The function SHALL show the seed's animal in its natural colors when the color is `original`, in every style. It SHALL NOT choose `original` by itself.

#### Scenario: Original asked for
- **WHEN** the function is called with seed `user-123` and color `original`
- **THEN** the result is the animal that `user-123` gets without a color, in its natural colors

#### Scenario: No color given
- **WHEN** the function is called for many different seeds without a color
- **THEN** no result is in the natural colors

## MODIFIED Requirements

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
