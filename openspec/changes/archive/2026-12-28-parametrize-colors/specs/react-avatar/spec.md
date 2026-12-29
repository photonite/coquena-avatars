# Spec Delta

## ADDED Requirements

### Requirement: Optional color
The component SHALL accept an optional color and show the same avatar that the core function returns for that seed, set of animals and color.

#### Scenario: Color given
- **WHEN** the component is rendered with seed `user-123`, the face style and color `red`
- **THEN** the image content is exactly the SVG that the core function returns for the same seed, style and color

#### Scenario: No color
- **WHEN** the component is rendered without a color
- **THEN** the seed chooses the color, as in the core function
