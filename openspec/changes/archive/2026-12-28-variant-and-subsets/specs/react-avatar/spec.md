# Spec Delta

## MODIFIED Requirements

### Requirement: Show the avatar for a seed
The component SHALL show, as an image, the same avatar that the core function returns for the same seed and the set of animals given as `variant`.

#### Scenario: Full style
- **WHEN** the component is rendered with seed `user-123` and the face style as `variant`
- **THEN** the image content is exactly the SVG that the core function returns for `user-123` and the face style

#### Scenario: Chosen animals
- **WHEN** the component is rendered with a `variant` holding only the llama
- **THEN** the image is one of the llama's avatars
